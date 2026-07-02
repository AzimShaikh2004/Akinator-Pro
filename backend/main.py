from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import psycopg2
from psycopg2 import pool
import uuid
import sys
import os

# Load environment variables
load_dotenv()

# Allow backend to find ai_engine folder
sys.path.append(os.path.abspath(".."))

from ai_engine.engine import AkinatorEngine

app = FastAPI(title="Akinator Pro API", version="2.0.0")

# Enable frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------------
# PostgreSQL Connection Pool
# -----------------------------------------
db_pool = pool.SimpleConnectionPool(
    minconn=1,
    maxconn=10,
    database=os.getenv("DB_NAME", "akinator_db"),
    user=os.getenv("DB_USER", "postgres"),
    password=os.getenv("DB_PASSWORD", "2580"),
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432"),
)


def get_conn():
    return db_pool.getconn()


def put_conn(conn):
    db_pool.putconn(conn)


# -----------------------------------------
# Session storage (multi-player support)
# -----------------------------------------
game_sessions = {}


# -----------------------------------------
# Pydantic Models
# -----------------------------------------
class Answer(BaseModel):
    session_id: str
    question_id: int
    answer: int


class ConfirmGuess(BaseModel):
    session_id: str
    correct: bool


class TeachCharacter(BaseModel):
    name: str
    description: str


class LeaderboardEntry(BaseModel):
    player: str
    win: bool


# -----------------------------------------
# Home
# -----------------------------------------
@app.get("/")
def home():
    return {"message": "Akinator Pro API v2.0 Running"}


# -----------------------------------------
# Load data from database
# -----------------------------------------
def load_data(category="characters"):
    conn = get_conn()
    try:
        cursor = conn.cursor()

        # Load characters
        cursor.execute("SELECT id, name, image_url FROM characters WHERE name NOT LIKE 'Character_%'")
        characters = [
            {"id": r[0], "name": r[1], "image": r[2]}
            for r in cursor.fetchall()
        ]

        # Deduplicate by name (keep first occurrence)
        seen = set()
        unique_chars = []
        for c in characters:
            if c["name"] not in seen:
                seen.add(c["name"])
                unique_chars.append(c)
        characters = unique_chars

        # Load answers
        cursor.execute("SELECT character_id, question_id, answer FROM character_answers")
        answers = {
            (r[0], r[1]): r[2]
            for r in cursor.fetchall()
        }

        # Load questions
        cursor.execute("SELECT id, question FROM questions")
        questions = [
            {"id": r[0], "text": r[1]}
            for r in cursor.fetchall()
        ]

        cursor.close()
        return characters, answers, questions
    finally:
        put_conn(conn)


# -----------------------------------------
# Start Game (returns session_id)
# -----------------------------------------
@app.get("/start")
def start_game():
    try:
        characters, answers, questions = load_data()

        if not characters:
            raise HTTPException(status_code=500, detail="No characters in database")

        if not questions:
            raise HTTPException(status_code=500, detail="No questions in database")

        session_id = str(uuid.uuid4())
        engine = AkinatorEngine(characters, answers, questions)

        q = engine.best_question()
        if not q:
            raise HTTPException(status_code=500, detail="No questions available")

        engine.asked_questions.add(q["id"])

        game_sessions[session_id] = {
            "engine": engine,
            "question_count": 1,
            "total_questions": len(questions),
        }

        return {
            "session_id": session_id,
            "question": q["text"],
            "question_id": q["id"],
            "question_number": 1,
            "total_questions": len(questions),
            "confidence": 0,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------------------
# Process Player Answer
# -----------------------------------------
@app.post("/answer")
def answer_question(data: Answer):
    session = game_sessions.get(data.session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Game session not found. Start a new game.")

    engine = session["engine"]

    try:
        # Process the answer
        engine.answer(data.question_id, data.answer)
        confidence = engine.confidence()
        
        # Check if local AI wants to guess
        guess = engine.guess()
        if guess:
            return {
                "guess": guess["name"],
                "image": guess.get("image"),
                "confirm": True,
                "confidence": confidence,
                "question_number": session["question_count"],
            }

        # Check if we should fallback to Gemini (God Mode)
        # Condition: either local ran out of questions, or asked 25 questions and still low confidence
        q = engine.best_question()
        questions_asked = len(engine.asked_questions)
        
        if not q or (questions_asked >= 25 and confidence < 50):
            # Run Gemini Fallback
            from ai_engine.gemini_fallback import ask_gemini_fallback
            
            # Reconstruct questions map
            q_map = {q_item["id"]: q_item["text"] for q_item in engine.questions}
            llm_guess = ask_gemini_fallback(engine.answer_history, q_map)
            
            if llm_guess:
                # LLM correctly generated a guess! Let's auto-learn it into the local database
                conn = get_conn()
                try:
                    cursor = conn.cursor()
                    # Insert the new character
                    cursor.execute("INSERT INTO characters (name, description) VALUES (%s, %s) ON CONFLICT (name) DO NOTHING RETURNING id",
                                   (llm_guess, "Generated by AI Fallback"))
                    res = cursor.fetchone()
                    if res:
                        char_id = res[0]
                        # Save the answers permanently
                        for qid, ans in engine.answer_history:
                            cursor.execute("INSERT INTO character_answers (character_id, question_id, answer) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
                                           (char_id, qid, ans))
                        conn.commit()
                    cursor.close()
                except Exception as e:
                    print("Auto-learn error:", e)
                    conn.rollback()
                finally:
                    put_conn(conn)
                    
                return {
                    "guess": llm_guess,
                    "image": None,
                    "confirm": True,
                    "confidence": 99, # LLM confidence
                    "question_number": session["question_count"],
                }

            # If LLM failed or isn't configured, fallback to force guess
            top = engine.force_guess()
            return {
                "guess": top["name"] if top else "I couldn't determine the character",
                "image": top.get("image") if top else None,
                "confirm": True,
                "confidence": confidence,
                "question_number": session["question_count"],
            }

        # Get next question
        engine.asked_questions.add(q["id"])
        session["question_count"] += 1

        return {
            "question": q["text"],
            "question_id": q["id"],
            "confidence": confidence,
            "question_number": session["question_count"],
            "total_questions": session["total_questions"],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------------------
# Teach AI when guess is wrong
# -----------------------------------------
@app.post("/teach")
def teach_character(data: TeachCharacter):
    if not data.name.strip():
        raise HTTPException(status_code=400, detail="Character name is required")

    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO characters (name, description) VALUES (%s, %s)",
            (data.name.strip(), data.description.strip()),
        )
        conn.commit()
        cursor.close()
        return {"message": f"'{data.name}' learned successfully!"}
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        put_conn(conn)


# -----------------------------------------
# End session (cleanup)
# -----------------------------------------
@app.post("/end/{session_id}")
def end_game(session_id: str):
    if session_id in game_sessions:
        del game_sessions[session_id]
    return {"message": "Session ended"}


# -----------------------------------------
# Update Leaderboard
# -----------------------------------------
@app.post("/leaderboard")
def update_leaderboard(data: LeaderboardEntry):
    if not data.player.strip():
        raise HTTPException(status_code=400, detail="Player name is required")

    conn = get_conn()
    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, games_played, wins FROM leaderboard WHERE player_name=%s",
            (data.player.strip(),),
        )

        player = cursor.fetchone()

        if player:
            games = player[1] + 1
            wins = player[2] + (1 if data.win else 0)
            cursor.execute(
                "UPDATE leaderboard SET games_played=%s, wins=%s WHERE player_name=%s",
                (games, wins, data.player.strip()),
            )
        else:
            cursor.execute(
                "INSERT INTO leaderboard(player_name, games_played, wins) VALUES(%s, 1, %s)",
                (data.player.strip(), 1 if data.win else 0),
            )

        conn.commit()
        cursor.close()
        return {"message": "Leaderboard updated"}
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        put_conn(conn)


# -----------------------------------------
# Get Leaderboard
# -----------------------------------------
@app.get("/leaderboard")
def get_leaderboard():
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT player_name, wins, games_played FROM leaderboard ORDER BY wins DESC LIMIT 10"
        )
        players = cursor.fetchall()
        cursor.close()

        return [
            {
                "rank": i + 1,
                "player": p[0],
                "wins": p[1],
                "games": p[2],
                "win_rate": round((p[1] / p[2]) * 100) if p[2] > 0 else 0,
            }
            for i, p in enumerate(players)
        ]
    finally:
        put_conn(conn)


# -----------------------------------------
# Get stats
# -----------------------------------------
@app.get("/stats")
def get_stats():
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM characters WHERE name NOT LIKE 'Character_%'")
        char_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM questions")
        q_count = cursor.fetchone()[0]
        cursor.close()

        return {
            "characters": char_count,
            "questions": q_count,
            "active_sessions": len(game_sessions),
        }
    finally:
        put_conn(conn)