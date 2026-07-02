import psycopg2
from dotenv import load_dotenv
import os

# Connect directly using the known credentials
conn = psycopg2.connect(dbname="akinator_db", user="postgres", password="2580", host="localhost", port="5432")
cursor = conn.cursor()

# Get the question mappings
cursor.execute("SELECT id, question FROM questions")
q_map = {row[1]: row[0] for row in cursor.fetchall()}

def get_qid(text):
    for q_text, qid in q_map.items():
        if text.lower() in q_text.lower():
            return qid
    return None

dhh_artists = [
    {
        "name": "MC Stan",
        "desc": "Indian DHH Rapper / Bigg Boss Winner",
        "answers": {
            get_qid("real"): 1,
            get_qid("male"): 1,
            get_qid("female"): 0,
            get_qid("india"): 1,
            get_qid("singer"): 1,
            get_qid("musician"): 1,
            get_qid("youtube"): 1,
            get_qid("tattoo"): 1,
            get_qid("television"): 1, # Bigg Boss
        }
    },
    {
        "name": "Emiway Bantai",
        "desc": "Indian Independent Rapper",
        "answers": {
            get_qid("real"): 1,
            get_qid("male"): 1,
            get_qid("female"): 0,
            get_qid("india"): 1,
            get_qid("singer"): 1,
            get_qid("musician"): 1,
            get_qid("youtube"): 1,
            get_qid("tattoo"): 0,
        }
    },
    {
        "name": "Divine",
        "desc": "Indian Rapper / Gully Boy",
        "answers": {
            get_qid("real"): 1,
            get_qid("male"): 1,
            get_qid("female"): 0,
            get_qid("india"): 1,
            get_qid("singer"): 1,
            get_qid("musician"): 1,
            get_qid("movie"): 1, # Gully Boy inspiration
        }
    },
    {
        "name": "Krsna",
        "desc": "Indian Lyricist / Rapper",
        "answers": {
            get_qid("real"): 1,
            get_qid("male"): 1,
            get_qid("female"): 0,
            get_qid("india"): 1,
            get_qid("singer"): 1,
            get_qid("musician"): 1,
            get_qid("youtube"): 1,
        }
    }
]

inserted = 0
for char in dhh_artists:
    cursor.execute("INSERT INTO characters (name, description) VALUES (%s, %s) ON CONFLICT (name) DO UPDATE SET description=%s RETURNING id",
                   (char["name"], char["desc"], char["desc"]))
    char_id = cursor.fetchone()[0]
    
    for qid, ans_val in char["answers"].items():
        if qid:
            cursor.execute("INSERT INTO character_answers (character_id, question_id, answer) VALUES (%s, %s, %s) ON CONFLICT (character_id, question_id) DO UPDATE SET answer=%s",
                           (char_id, qid, ans_val, ans_val))
    inserted += 1

conn.commit()
cursor.close()
conn.close()
print(f"Successfully added {inserted} DHH artists!")
