import psycopg2
from dotenv import load_dotenv
import os

load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'backend', '.env'))

DB_NAME = os.getenv("DB_NAME", "akinator_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "2580")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

famous_indians = [
    {"name": "Rahul Gandhi", "desc": "Indian Politician", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 16: 1, 23: 1, 26: 0}},
    {"name": "Narendra Modi", "desc": "Prime Minister of India", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 16: 1, 23: 1, 26: 0}},
    {"name": "Virat Kohli", "desc": "Indian Cricketer", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 16: 0, 23: 1, 11: 1}},
    {"name": "Shah Rukh Khan", "desc": "Bollywood Actor", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 13: 1, 23: 1, 26: 0}},
    {"name": "Amitabh Bachchan", "desc": "Bollywood Actor", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 13: 1, 23: 1, 26: 0}},
    {"name": "MS Dhoni", "desc": "Indian Cricketer", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 16: 0, 23: 1, 11: 1}},
    {"name": "Priyanka Chopra", "desc": "Bollywood Actress", "ans": {1: 1, 2: 0, 3: 1, 5: 1, 13: 1, 23: 1, 26: 0}},
    {"name": "Salman Khan", "desc": "Bollywood Actor", "ans": {1: 1, 2: 1, 3: 0, 5: 1, 13: 1, 23: 1, 26: 0}}
]

def seed_indians():
    conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT)
    cursor = conn.cursor()
    
    for char in famous_indians:
        cursor.execute("INSERT INTO characters (name, description) VALUES (%s, %s) ON CONFLICT (name) DO UPDATE SET description=%s RETURNING id",
                       (char["name"], char["desc"], char["desc"]))
        char_id = cursor.fetchone()[0]
        
        for qid, ans_val in char["ans"].items():
            cursor.execute("INSERT INTO character_answers (character_id, question_id, answer) VALUES (%s, %s, %s) ON CONFLICT (character_id, question_id) DO UPDATE SET answer=%s",
                           (char_id, qid, ans_val, ans_val))
                           
    conn.commit()
    cursor.close()
    conn.close()
    print("Seeded top Indian personalities!")

if __name__ == "__main__":
    seed_indians()
