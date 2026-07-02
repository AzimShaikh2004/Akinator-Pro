import urllib.request
import urllib.parse
import json
import psycopg2
from dotenv import load_dotenv
import os
import sys

# Load env variables for database connection
load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'backend', '.env'))

DB_NAME = os.getenv("DB_NAME", "akinator_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "2580")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

def query_wikidata(query):
    url = 'https://query.wikidata.org/sparql'
    req = urllib.request.Request(
        url + '?query=' + urllib.parse.quote(query), 
        headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'AkinatorBot/1.0'}
    )
    try:
        res = urllib.request.urlopen(req, timeout=30)
        data = json.loads(res.read())
        return data['results']['bindings']
    except Exception as e:
        print(f"Wikidata query failed: {e}")
        return []

# We'll map Wikidata properties to our 60 questions using heuristic rules.
def map_character_to_answers(props):
    """
    props: dict with keys like gender, citizenship, occupation, alive (bool), fictional (bool), name
    Returns a dict {question_id: answer_value (0-4)}
    YES = 1, NO = 0, PROBABLY = 2, PROBABLY_NOT = 3, DONT_KNOW = 4
    """
    ans = {}
    
    # 1. Is your character real?
    ans[1] = 0 if props.get('fictional') else 1
    
    # 2. Is your character male?
    gender = str(props.get('gender')).lower()
    if 'male' in gender and 'female' not in gender:
        ans[2] = 1
    elif 'female' in gender:
        ans[2] = 0
    else:
        ans[2] = 4
        
    # 3. Is your character a female?
    if ans[2] == 0: ans[3] = 1
    elif ans[2] == 1: ans[3] = 0
    
    # 5. Are they from India?
    country = str(props.get('citizenship')).lower()
    if 'india' in country:
        ans[5] = 1
    elif country != 'none':
        ans[5] = 0
        
    # 13. Are they an actor?
    occ = str(props.get('occupation')).lower()
    if 'actor' in occ or 'actress' in occ:
        ans[13] = 1
    else:
        ans[13] = 4 # Might be an actor too, don't know for sure
        
    # 16. Politician?
    if 'politician' in occ:
        ans[16] = 1
        
    # 19. Singer/Musician?
    if 'singer' in occ or 'musician' in occ:
        ans[19] = 1
        
    # 23. Still alive?
    ans[23] = 1 if props.get('alive') else 0

    return ans

def insert_characters(characters_list):
    # Connect to PostgreSQL
    conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT)
    cursor = conn.cursor()
    
    # Load all questions to get IDs
    cursor.execute("SELECT id, question FROM questions")
    q_map = {r[0]: r[1] for r in cursor.fetchall()}
    
    inserted = 0
    for char in characters_list:
        name = char['name']
        desc = char['desc']
        answers = map_character_to_answers(char)
        
        try:
            # Insert character
            cursor.execute(
                "INSERT INTO characters (name, description, image_url) VALUES (%s, %s, %s) ON CONFLICT (name) DO UPDATE SET description=%s RETURNING id",
                (name, desc, None, desc)
            )
            char_id = cursor.fetchone()[0]
            
            # Insert mapped answers
            for qid, ans_val in answers.items():
                if qid in q_map:
                    cursor.execute(
                        "INSERT INTO character_answers (character_id, question_id, answer) VALUES (%s, %s, %s) ON CONFLICT (character_id, question_id) DO UPDATE SET answer=%s",
                        (char_id, qid, ans_val, ans_val)
                    )
            
            inserted += 1
            if inserted % 100 == 0:
                print(f"Inserted {inserted} characters...")
                
        except Exception as e:
            print(f"Error inserting {name}: {e}")
            conn.rollback()
            continue
            
    conn.commit()
    cursor.close()
    conn.close()
    return inserted

def main():
    print("Starting Massive Wikidata Extraction...")
    
    # 1. Global Politicians
    q_politicians = '''
    SELECT ?itemLabel ?genderLabel ?countryLabel ?occupationLabel (BOUND(?dod) AS ?isDead) WHERE {
      ?item wdt:P31 wd:Q5; wdt:P106 wd:Q82955; wikibase:sitelinks ?sl .
      OPTIONAL { ?item wdt:P570 ?dod . }
      OPTIONAL { ?item wdt:P21 ?gender . }
      OPTIONAL { ?item wdt:P27 ?country . }
      OPTIONAL { ?item wdt:P106 ?occupation . }
      FILTER(?sl > 80)
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 500
    '''
    
    # 2. Global Actors
    q_actors = '''
    SELECT ?itemLabel ?genderLabel ?countryLabel ?occupationLabel (BOUND(?dod) AS ?isDead) WHERE {
      ?item wdt:P31 wd:Q5; wdt:P106 wd:Q33999; wikibase:sitelinks ?sl .
      OPTIONAL { ?item wdt:P570 ?dod . }
      OPTIONAL { ?item wdt:P21 ?gender . }
      OPTIONAL { ?item wdt:P27 ?country . }
      OPTIONAL { ?item wdt:P106 ?occupation . }
      FILTER(?sl > 80)
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 1000
    '''
    
    # 3. Fictional Characters
    q_fictional = '''
    SELECT ?itemLabel ?genderLabel ?occupationLabel WHERE {
      ?item wdt:P31 wd:Q95074; wikibase:sitelinks ?sl .
      OPTIONAL { ?item wdt:P21 ?gender . }
      OPTIONAL { ?item wdt:P106 ?occupation . }
      FILTER(?sl > 30)
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 500
    '''
    
    # 4. Global Athletes
    q_athletes = '''
    SELECT ?itemLabel ?genderLabel ?countryLabel ?occupationLabel (BOUND(?dod) AS ?isDead) WHERE {
      ?item wdt:P31 wd:Q5; wdt:P106 wd:Q2066131; wikibase:sitelinks ?sl .
      OPTIONAL { ?item wdt:P570 ?dod . }
      OPTIONAL { ?item wdt:P21 ?gender . }
      OPTIONAL { ?item wdt:P27 ?country . }
      OPTIONAL { ?item wdt:P106 ?occupation . }
      FILTER(?sl > 60)
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 500
    '''
    
    # 5. Global Scientists
    q_scientists = '''
    SELECT ?itemLabel ?genderLabel ?countryLabel ?occupationLabel (BOUND(?dod) AS ?isDead) WHERE {
      ?item wdt:P31 wd:Q5; wdt:P106 wd:Q901; wikibase:sitelinks ?sl .
      OPTIONAL { ?item wdt:P570 ?dod . }
      OPTIONAL { ?item wdt:P21 ?gender . }
      OPTIONAL { ?item wdt:P27 ?country . }
      OPTIONAL { ?item wdt:P106 ?occupation . }
      FILTER(?sl > 60)
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 300
    '''
    
    chars = []
    
    def process_bindings(bindings, is_fictional=False):
        for b in bindings:
            name = b.get('itemLabel', {}).get('value', '')
            if not name or name.startswith('Q'): continue # Skip unresolved labels
            
            chars.append({
                'name': name,
                'desc': 'Fictional Character' if is_fictional else 'Real Person',
                'fictional': is_fictional,
                'gender': b.get('genderLabel', {}).get('value', 'none'),
                'citizenship': b.get('countryLabel', {}).get('value', 'none'),
                'occupation': b.get('occupationLabel', {}).get('value', 'none'),
                'alive': not (b.get('isDead', {}).get('value') == 'true')
            })

    print("Fetching Politicians...")
    process_bindings(query_wikidata(q_politicians))
    
    print("Fetching Actors...")
    process_bindings(query_wikidata(q_actors))
    
    print("Fetching Fictional Characters...")
    process_bindings(query_wikidata(q_fictional), is_fictional=True)

    print("Fetching Athletes...")
    process_bindings(query_wikidata(q_athletes))

    print("Fetching Scientists...")
    process_bindings(query_wikidata(q_scientists))
    
    # Deduplicate by name
    seen = set()
    unique_chars = []
    for c in chars:
        if c['name'] not in seen:
            seen.add(c['name'])
            unique_chars.append(c)
            
    print(f"Total unique characters fetched: {len(unique_chars)}")
    
    print("Inserting into database...")
    inserted = insert_characters(unique_chars)
    print(f"Successfully inserted {inserted} new characters!")

if __name__ == "__main__":
    main()
