"""
Akinator Pro — Database Seeder
Cleans the database and seeds it with 50+ real characters,
60+ questions, and a hand-curated accurate answer matrix.

Answer codes: 0=No, 1=Yes, 2=Probably, 3=Probably Not, 4=Don't Know
"""

import psycopg2
import os
from dotenv import load_dotenv

# Load env from backend
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "backend", ".env"))

conn = psycopg2.connect(
    database=os.getenv("DB_NAME", "akinator_db"),
    user=os.getenv("DB_USER", "postgres"),
    password=os.getenv("DB_PASSWORD", "2580"),
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432"),
)

cursor = conn.cursor()

# =========================================
# STEP 1: Clean existing data
# =========================================
print("Cleaning existing data...")
cursor.execute("DELETE FROM character_answers")
cursor.execute("DELETE FROM characters")
cursor.execute("DELETE FROM questions")
conn.commit()
print("Database cleaned.")

# =========================================
# STEP 2: Insert Questions (60+)
# =========================================
questions = [
    # --- Identity ---
    "Is your character a real person?",                   # 1
    "Is your character male?",                            # 2
    "Is your character alive today?",                     # 3
    "Is your character older than 50?",                   # 4

    # --- Media / Origin ---
    "Is your character from a movie?",                    # 5
    "Is your character from a TV show?",                  # 6
    "Is your character from anime or manga?",             # 7
    "Is your character from a video game?",               # 8
    "Is your character from a book or novel?",            # 9
    "Is your character from a cartoon?",                  # 10

    # --- Profession (Real) ---
    "Is your character a scientist or inventor?",         # 11
    "Is your character a politician or world leader?",    # 12
    "Is your character an athlete or sportsperson?",      # 13
    "Is your character a musician or singer?",            # 14
    "Is your character an actor or actress?",             # 15
    "Is your character a YouTuber or content creator?",   # 16
    "Is your character a businessman or entrepreneur?",   # 17

    # --- Fiction traits ---
    "Is your character a superhero?",                     # 18
    "Is your character a villain or antagonist?",         # 19
    "Does your character have magical or supernatural powers?", # 20
    "Is your character a warrior or fighter?",            # 21
    "Is your character a king, queen, or royalty?",       # 22
    "Is your character a robot or AI?",                   # 23
    "Is your character an alien or non-human?",           # 24

    # --- Appearance ---
    "Does your character wear glasses?",                  # 25
    "Does your character have a beard or facial hair?",   # 26
    "Is your character bald or nearly bald?",             # 27
    "Does your character wear a cape?",                   # 28
    "Does your character wear a mask or helmet?",         # 29
    "Does your character have unusual hair color?",       # 30

    # --- Abilities ---
    "Can your character fly?",                            # 31
    "Does your character have super strength?",           # 32
    "Does your character use a sword or blade?",          # 33
    "Does your character use guns or firearms?",          # 34
    "Is your character extremely intelligent or genius?", # 35

    # --- Universes ---
    "Is your character from Marvel?",                     # 36
    "Is your character from DC Comics?",                  # 37
    "Is your character from Disney or Pixar?",            # 38
    "Is your character from Harry Potter?",               # 39
    "Is your character from Star Wars?",                  # 40
    "Is your character from Naruto?",                     # 41
    "Is your character from Dragon Ball?",                # 42
    "Is your character from One Piece?",                  # 43

    # --- Personality ---
    "Is your character known for being funny or humorous?",   # 44
    "Is your character known for being serious or brooding?", # 45
    "Is your character known for being kind and heroic?",     # 46
    "Is your character known for being evil or cruel?",       # 47

    # --- Location ---
    "Is your character associated with America?",         # 48
    "Is your character associated with India?",           # 49
    "Is your character associated with Japan?",           # 50
    "Is your character associated with Europe?",          # 51

    # --- Popularity ---
    "Is your character extremely famous worldwide?",      # 52
    "Is your character popular among children?",          # 53
    "Is your character associated with sports?",          # 54

    # --- Extra distinguishing ---
    "Does your character have a love interest or romantic storyline?", # 55
    "Is your character part of a team or group?",         # 56
    "Does your character have a signature catchphrase?",  # 57
    "Has your character appeared in multiple movies or shows?", # 58
    "Is your character associated with technology?",      # 59
    "Does your character have a tragic backstory?",       # 60
]

print(f"Inserting {len(questions)} questions...")
question_ids = {}
for i, q in enumerate(questions):
    cursor.execute(
        "INSERT INTO questions (question) VALUES (%s) RETURNING id",
        (q,)
    )
    qid = cursor.fetchone()[0]
    question_ids[i + 1] = qid  # Map 1-based index to actual DB id

conn.commit()
print(f"{len(questions)} questions inserted.")

# =========================================
# STEP 3: Insert Characters (50+)
# =========================================
characters = [
    # (name, description, image_url)
    # --- Superheroes & Comic Characters ---
    ("Spider-Man", "Marvel superhero, Peter Parker", "https://upload.wikimedia.org/wikipedia/en/2/21/Web_of_Spider-Man_Vol_1_129-1.png"),
    ("Batman", "DC superhero, Bruce Wayne, the Dark Knight", "https://upload.wikimedia.org/wikipedia/en/c/c7/Batman_Infobox.jpg"),
    ("Superman", "DC superhero, Clark Kent, Man of Steel", "https://upload.wikimedia.org/wikipedia/en/3/35/Supermanflying.png"),
    ("Iron Man", "Marvel superhero, Tony Stark", "https://upload.wikimedia.org/wikipedia/en/4/47/Iron_Man_%28circa_2018%29.png"),
    ("Captain America", "Marvel superhero, Steve Rogers", "https://upload.wikimedia.org/wikipedia/en/a/a1/Captain_America_Sam_Wilson.jpg"),
    ("Thor", "Marvel superhero, God of Thunder", "https://upload.wikimedia.org/wikipedia/en/1/13/Thor_odinson.jpg"),
    ("Hulk", "Marvel superhero, Bruce Banner", "https://upload.wikimedia.org/wikipedia/en/a/aa/Hulk_%28circa_2019%29.png"),
    ("Wonder Woman", "DC superhero, Diana Prince", "https://upload.wikimedia.org/wikipedia/en/9/93/Wonder_Woman.jpg"),
    ("Joker", "DC villain, Batman's nemesis", "https://upload.wikimedia.org/wikipedia/en/1/17/Joker_DC.jpg"),
    ("Thanos", "Marvel villain, the Mad Titan", "https://upload.wikimedia.org/wikipedia/en/b/b6/Thanos_MCU_Infobox.jpg"),
    ("Deadpool", "Marvel antihero, Wade Wilson", "https://upload.wikimedia.org/wikipedia/en/3/3a/Deadpool_%28Marvel_Comics%29_character_poster.jpg"),
    ("Black Panther", "Marvel superhero, T'Challa", "https://upload.wikimedia.org/wikipedia/en/a/a0/Black_Panther_%28T%27Challa_-_circa_2018%29.png"),
    ("Wolverine", "Marvel mutant, Logan", "https://upload.wikimedia.org/wikipedia/en/6/6f/Wolverine_%28character%29.png"),

    # --- Anime / Manga ---
    ("Goku", "Dragon Ball protagonist, Saiyan warrior", "https://upload.wikimedia.org/wikipedia/en/4/4c/GokuAnime.png"),
    ("Naruto Uzumaki", "Naruto protagonist, ninja who becomes Hokage", "https://upload.wikimedia.org/wikipedia/en/9/99/NarutoUzumaki.png"),
    ("Luffy", "One Piece protagonist, rubber pirate captain", "https://upload.wikimedia.org/wikipedia/en/0/0d/Monkey_D_Luffy.png"),
    ("Saitama", "One Punch Man, hero for fun", "https://upload.wikimedia.org/wikipedia/en/c/c0/Saitama_%28One-Punch_Man%29.png"),
    ("Light Yagami", "Death Note protagonist, genius student", "https://upload.wikimedia.org/wikipedia/en/3/35/Light_from_Death_Note.jpg"),
    ("Vegeta", "Dragon Ball, Saiyan prince", "https://upload.wikimedia.org/wikipedia/en/7/74/Vegeta.png"),
    ("Itachi Uchiha", "Naruto, tragic ninja antihero", None),
    ("Eren Yeager", "Attack on Titan protagonist", None),

    # --- Harry Potter ---
    ("Harry Potter", "The Boy Who Lived, wizard", "https://upload.wikimedia.org/wikipedia/en/d/d7/Harry_Potter_character_poster.jpg"),
    ("Hermione Granger", "Harry Potter's brilliant friend", "https://upload.wikimedia.org/wikipedia/en/d/d3/Hermione_Granger_poster.jpg"),
    ("Voldemort", "Harry Potter main villain, Dark Lord", "https://upload.wikimedia.org/wikipedia/en/a/a3/Lordvoldemort.jpg"),
    ("Dumbledore", "Hogwarts headmaster, wise wizard", None),
    ("Snape", "Hogwarts potions professor, complex character", None),
    ("Draco Malfoy", "Harry Potter's rival at Hogwarts", None),

    # --- Star Wars ---
    ("Darth Vader", "Star Wars villain, Anakin Skywalker", "https://upload.wikimedia.org/wikipedia/en/7/76/Darth_Vader.jpg"),
    ("Yoda", "Star Wars, wise Jedi Master", "https://upload.wikimedia.org/wikipedia/en/6/6f/Yoda_Attack_of_the_Clones.png"),
    ("Luke Skywalker", "Star Wars hero, Jedi Knight", None),

    # --- Disney / Pixar ---
    ("Elsa", "Frozen, ice queen of Arendelle", None),
    ("Simba", "The Lion King, lion prince", None),
    ("Buzz Lightyear", "Toy Story, space ranger toy", None),
    ("Mickey Mouse", "Disney mascot, iconic cartoon mouse", None),

    # --- Real People: Athletes ---
    ("Cristiano Ronaldo", "Portuguese football legend", "https://upload.wikimedia.org/wikipedia/commons/8/8c/Cristiano_Ronaldo_2018.jpg"),
    ("Lionel Messi", "Argentine football GOAT", "https://upload.wikimedia.org/wikipedia/commons/b/b4/Lionel-Messi-Argentina-2022-FIFA-World-Cup_%28cropped%29.jpg"),
    ("Virat Kohli", "Indian cricket legend", None),
    ("MS Dhoni", "Indian cricket captain, Captain Cool", None),
    ("LeBron James", "American basketball superstar", None),

    # --- Real People: Tech ---
    ("Elon Musk", "Tech entrepreneur, Tesla/SpaceX CEO", "https://upload.wikimedia.org/wikipedia/commons/3/34/Elon_Musk_Royal_Society_%28crop2%29.jpg"),
    ("Mark Zuckerberg", "Facebook/Meta founder", None),
    ("Bill Gates", "Microsoft co-founder", None),
    ("Steve Jobs", "Apple co-founder (deceased)", None),

    # --- Real People: Scientists ---
    ("Albert Einstein", "Physicist, theory of relativity", "https://upload.wikimedia.org/wikipedia/commons/d/d3/Albert_Einstein_Head.jpg"),
    ("Stephen Hawking", "Physicist, black holes expert (deceased)", None),

    # --- Real People: Entertainers ---
    ("Taylor Swift", "American pop/country singer", None),
    ("Shah Rukh Khan", "Bollywood King Khan", None),
    ("MrBeast", "American YouTuber, philanthropy", None),
    ("PewDiePie", "Swedish YouTuber, gaming content", None),
    ("Dwayne Johnson", "The Rock, actor and wrestler", None),
    ("Leonardo DiCaprio", "American actor, Titanic star", None),

    # --- Real People: Leaders ---
    ("Narendra Modi", "Prime Minister of India", None),
    ("Barack Obama", "44th President of the United States", None),
    ("Mahatma Gandhi", "Indian independence leader (deceased)", None),

    # --- Video Game Characters ---
    ("Mario", "Nintendo's iconic plumber", "https://upload.wikimedia.org/wikipedia/en/a/a9/MarioNSMBUDeluxe.png"),
    ("Kratos", "God of War protagonist", None),
    ("Master Chief", "Halo protagonist, Spartan soldier", None),
]

print(f"Inserting {len(characters)} characters...")
char_ids = {}
for name, desc, image in characters:
    cursor.execute(
        "INSERT INTO characters (name, description, image_url) VALUES (%s, %s, %s) ON CONFLICT (name) DO UPDATE SET description=%s, image_url=%s RETURNING id",
        (name, desc, image, desc, image)
    )
    cid = cursor.fetchone()[0]
    char_ids[name] = cid

conn.commit()
print(f"{len(characters)} characters inserted.")

# =========================================
# STEP 4: Hand-Curated Answer Matrix
# =========================================
# Format: character_name -> {question_index: answer}
# 0=No, 1=Yes, 2=Probably, 3=Probably Not, 4=Don't Know
# Question indices are 1-based matching the questions list above

print("Building answer matrix...")

answer_matrix = {
    # ===== SUPERHEROES =====
    "Spider-Man": {
        1:0, 2:1, 3:1, 4:0,  # fictional, male, alive (in comics), young
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,  # movie, tv, not anime, video game, books, cartoon
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,  # not real professions
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,  # superhero, powers, fighter
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,  # mask yes
        31:0, 32:1, 33:0, 34:0, 35:1,  # cant fly, super strength, genius
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,  # Marvel
        44:1, 45:0, 46:1, 47:0,  # funny, kind
        48:1, 49:0, 50:0, 51:0,  # America
        52:1, 53:1, 54:0,  # famous, popular with kids
        55:1, 56:1, 57:1, 58:1, 59:1, 60:1,  # love interest, team (Avengers), catchphrase, multiple movies, tech, tragic
    },
    "Batman": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:2,  # also a businessman
        18:1, 19:0, 20:0, 21:1, 22:0, 23:0, 24:0,  # no superpowers
        25:0, 26:0, 27:0, 28:1, 29:1, 30:0,  # cape, mask
        31:0, 32:0, 33:0, 34:0, 35:1,  # no fly, no strength, genius
        36:0, 37:1, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,  # DC
        44:0, 45:1, 46:1, 47:0,  # serious, heroic
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:1, 60:1,  # tragic backstory (parents)
    },
    "Superman": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:1,  # alien (Kryptonian)
        25:1, 26:0, 27:0, 28:1, 29:0, 30:0,  # glasses (Clark Kent), cape
        31:1, 32:1, 33:0, 34:0, 35:1,  # can fly, super strength
        36:0, 37:1, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,  # DC
        44:0, 45:0, 46:1, 47:0,  # kind/heroic
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,  # tragic (Krypton destroyed)
    },
    "Iron Man": {
        1:0, 2:1, 3:0, 4:2,  # died in Endgame
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:1,  # scientist + businessman
        18:1, 19:0, 20:0, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:1, 30:0,  # goatee, helmet
        31:1, 32:1, 33:0, 34:0, 35:1,  # flies with suit, genius
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,  # Marvel
        44:1, 45:0, 46:1, 47:0,  # funny, heroic
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:2, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:1, 60:1,  # tech genius
    },
    "Captain America": {
        1:0, 2:1, 3:1, 4:1,  # technically over 100
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,  # helmet/mask
        31:0, 32:1, 33:0, 34:0, 35:0,  # super strength, not genius
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,  # very American
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Thor": {
        1:0, 2:1, 3:1, 4:1,  # thousands of years old
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:1, 23:0, 24:1,  # royalty, alien (Asgardian)
        25:0, 26:1, 27:0, 28:1, 29:1, 30:1,  # beard, cape, helmet, blond
        31:1, 32:1, 33:0, 34:0, 35:0,  # flies (hammer), strong
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:2,  # Asgard ~ Norse/Europe
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Hulk": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,  # Bruce Banner is a scientist
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:1, 26:0, 27:0, 28:0, 29:0, 30:1,  # glasses (Banner), green hair/skin
        31:0, 32:1, 33:0, 34:0, 35:1,  # super strength, genius (Banner)
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:2, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Wonder Woman": {
        1:0, 2:0, 3:1, 4:1,  # female, ancient
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:1, 23:0, 24:0,  # royalty (Amazon princess)
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:1, 32:1, 33:1, 34:0, 35:1,  # flies, strong, sword, smart
        36:0, 37:1, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,  # Greek mythology
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:1,
    },
    "Joker": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:0, 21:1, 22:0, 23:0, 24:0,  # villain
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # green hair
        31:0, 32:0, 33:0, 34:1, 35:1,  # uses guns, genius
        36:0, 37:1, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:0, 47:1,  # funny but evil
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,  # tragic backstory
    },
    "Thanos": {
        1:0, 2:1, 3:0, 4:1,  # dead in MCU
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:1, 21:1, 22:1, 23:0, 24:1,  # villain, powerful, royalty, alien
        25:0, 26:0, 27:1, 28:0, 29:1, 30:0,  # bald, helmet
        31:0, 32:1, 33:0, 34:0, 35:1,  # strong, intelligent
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:1,  # serious, evil
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:0, 56:0, 57:1, 58:1, 59:1, 60:1,
    },
    "Deadpool": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:2, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,  # antihero
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,  # full body mask
        31:0, 32:1, 33:1, 34:1, 35:0,  # swords + guns
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:2, 47:0,  # very funny
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Black Panther": {
        1:0, 2:1, 3:0, 4:0,  # T'Challa died
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:1, 23:0, 24:0,  # king
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,
        31:0, 32:1, 33:1, 34:0, 35:1,
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:0,  # Africa (Wakanda)
        52:1, 53:2, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:1, 60:1,
    },
    "Wolverine": {
        1:0, 2:1, 3:1, 4:1,  # very old mutant
        5:1, 6:1, 7:0, 8:1, 9:1, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:1, 30:0,  # facial hair, mask
        31:0, 32:1, 33:1, 34:0, 35:0,  # claws (blades), strong
        36:1, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:1,
    },

    # ===== ANIME =====
    "Goku": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:1, 8:1, 9:0, 10:0,  # anime
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:1,  # Saiyan (alien)
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # spiky black hair
        31:1, 32:1, 33:0, 34:0, 35:0,  # flies, super strong
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:1, 43:0,  # Dragon Ball
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:1, 51:0,  # Japan
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Naruto Uzumaki": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:1, 7:1, 8:1, 9:0, 10:0,
        11:0, 12:2, 13:0, 14:0, 15:0, 16:0, 17:0,  # becomes Hokage (leader)
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # blond spiky hair
        31:0, 32:1, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:1, 42:0, 43:0,  # Naruto
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,  # orphan backstory
    },
    "Luffy": {
        1:0, 2:1, 3:1, 4:0,
        5:0, 6:1, 7:1, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:1, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:1,  # One Piece
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:1, 54:0,
        55:0, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Saitama": {
        1:0, 2:1, 3:1, 4:0,
        5:0, 6:1, 7:1, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:1, 28:1, 29:0, 30:0,  # bald, cape
        31:0, 32:1, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:0, 54:0,
        55:0, 56:1, 57:1, 58:1, 59:0, 60:0,
    },
    "Light Yagami": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:1, 7:1, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:1, 21:0, 22:0, 23:0, 24:0,  # villain with supernatural
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,  # genius
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:1,  # serious, evil
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:0, 59:0, 60:1,
    },
    "Vegeta": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:1, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:2, 19:0, 20:1, 21:1, 22:1, 23:0, 24:1,  # prince, alien
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # spiky hair
        31:1, 32:1, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:1, 43:0,  # Dragon Ball
        44:0, 45:1, 46:2, 47:0,  # arrogant but heroic later
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Itachi Uchiha": {
        1:0, 2:1, 3:0, 4:0,  # died in series
        5:0, 6:1, 7:1, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:2, 20:1, 21:1, 22:0, 23:0, 24:0,  # antihero
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:1, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:1, 42:0, 43:0,  # Naruto
        44:0, 45:1, 46:2, 47:0,
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:0, 54:0,
        55:0, 56:1, 57:0, 58:0, 59:0, 60:1,  # very tragic
    },
    "Eren Yeager": {
        1:0, 2:1, 3:0, 4:0,  # died
        5:0, 6:1, 7:1, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:1, 21:1, 22:0, 23:0, 24:0,  # becomes villain
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:1, 33:1, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:2,  # complex morality
        48:0, 49:0, 50:1, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:1, 57:1, 58:0, 59:0, 60:1,
    },

    # ===== HARRY POTTER =====
    "Harry Potter": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,  # wizard
        25:1, 26:0, 27:0, 28:1, 29:0, 30:0,  # glasses, cape (wizard robes)
        31:1, 32:0, 33:1, 34:0, 35:0,  # flies (broom), sword of Gryffindor
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,  # Harry Potter universe
        44:0, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,  # UK
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:1,  # orphan
    },
    "Hermione Granger": {
        1:0, 2:0, 3:1, 4:0,  # female
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:1, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:1, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,  # very smart
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:0,
    },
    "Voldemort": {
        1:0, 2:1, 3:0, 4:1,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:1, 21:1, 22:0, 23:0, 24:0,  # villain, wizard
        25:0, 26:0, 27:1, 28:1, 29:0, 30:0,  # bald
        31:1, 32:0, 33:0, 34:0, 35:1,  # flies, genius
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:1,  # evil
        48:0, 49:0, 50:0, 51:1,
        52:1, 53:1, 54:0,
        55:0, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Dumbledore": {
        1:0, 2:1, 3:0, 4:1,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:1, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:1, 27:0, 28:1, 29:0, 30:0,  # glasses, long beard, robes
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Snape": {
        1:0, 2:1, 3:0, 4:1,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:2, 20:1, 21:0, 22:0, 23:0, 24:0,  # complex anti-hero
        25:0, 26:0, 27:0, 28:1, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:2, 47:0,  # serious, secretly heroic
        48:0, 49:0, 50:0, 51:1,
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Draco Malfoy": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:2, 20:1, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:1, 29:0, 30:1,  # blond
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:1, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:0, 47:2,  # bully but redeemable
        48:0, 49:0, 50:0, 51:1,
        52:1, 53:1, 54:0,
        55:0, 56:1, 57:1, 58:1, 59:0, 60:0,
    },

    # ===== STAR WARS =====
    "Darth Vader": {
        1:0, 2:1, 3:0, 4:1,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:1, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:1, 29:1, 30:0,  # cape, helmet/mask
        31:0, 32:1, 33:1, 34:0, 35:1,  # lightsaber
        36:0, 37:0, 38:0, 39:0, 40:1, 41:0, 42:0, 43:0,  # Star Wars
        44:0, 45:1, 46:0, 47:1,
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:1, 60:1,  # tragic (Anakin)
    },
    "Yoda": {
        1:0, 2:1, 3:0, 4:1,  # 900 years old
        5:1, 6:1, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:1, 21:1, 22:0, 23:0, 24:1,  # alien
        25:0, 26:0, 27:1, 28:0, 29:0, 30:1,  # bald, green
        31:0, 32:0, 33:1, 34:0, 35:1,  # lightsaber, wise
        36:0, 37:0, 38:0, 39:0, 40:1, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:0, 56:1, 57:1, 58:1, 59:0, 60:1,
    },
    "Luke Skywalker": {
        1:0, 2:1, 3:1, 4:1,
        5:1, 6:1, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:1,
        31:0, 32:0, 33:1, 34:0, 35:0,  # lightsaber
        36:0, 37:0, 38:0, 39:0, 40:1, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:1,
    },

    # ===== DISNEY =====
    "Elsa": {
        1:0, 2:0, 3:1, 4:0,  # female
        5:1, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:1, 15:0, 16:0, 17:0,  # sings
        18:0, 19:0, 20:1, 21:0, 22:1, 23:0, 24:0,  # queen, ice powers
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # platinum blonde
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:1, 39:0, 40:0, 41:0, 42:0, 43:0,  # Disney
        44:0, 45:1, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,  # Scandinavian-inspired
        52:1, 53:1, 54:0,
        55:0, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Simba": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:1, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:1, 22:1, 23:0, 24:1,  # lion king, animal
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:1, 39:0, 40:0, 41:0, 42:0, 43:0,  # Disney
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Buzz Lightyear": {
        1:0, 2:1, 3:1, 4:0,
        5:1, 6:1, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:0, 21:1, 22:0, 23:1, 24:0,  # robot/toy
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,  # helmet
        31:1, 32:0, 33:0, 34:1, 35:0,
        36:0, 37:0, 38:1, 39:0, 40:0, 41:0, 42:0, 43:0,  # Disney/Pixar
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:0, 56:1, 57:1, 58:1, 59:1, 60:0,
    },
    "Mickey Mouse": {
        1:0, 2:1, 3:1, 4:1,  # been around since 1928
        5:1, 6:1, 7:0, 8:1, 9:0, 10:1,  # cartoon
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:1,  # non-human (mouse)
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:1, 39:0, 40:0, 41:0, 42:0, 43:0,  # Disney
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:0, 58:1, 59:0, 60:0,
    },

    # ===== REAL PEOPLE: ATHLETES =====
    "Cristiano Ronaldo": {
        1:1, 2:1, 3:1, 4:0,  # real, male, alive, under 50
        5:0, 6:0, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:0, 16:0, 17:1,  # athlete, businessman
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:0,
        48:0, 49:0, 50:0, 51:1,  # Europe (Portugal)
        52:1, 53:1, 54:1,
        55:1, 56:1, 57:1, 58:0, 59:0, 60:0,
    },
    "Lionel Messi": {
        1:1, 2:1, 3:1, 4:0,
        5:0, 6:0, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,  # plays in America (MLS)
        52:1, 53:1, 54:1,
        55:1, 56:1, 57:0, 58:0, 59:0, 60:0,
    },
    "Virat Kohli": {
        1:1, 2:1, 3:1, 4:0,
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:0,
        48:0, 49:1, 50:0, 51:0,  # India
        52:1, 53:1, 54:1,
        55:1, 56:1, 57:1, 58:0, 59:0, 60:0,
    },
    "MS Dhoni": {
        1:1, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:0, 49:1, 50:0, 51:0,
        52:1, 53:1, 54:1,
        55:1, 56:1, 57:1, 58:0, 59:0, 60:0,
    },
    "LeBron James": {
        1:1, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:1,
        55:1, 56:1, 57:1, 58:0, 59:0, 60:0,
    },

    # ===== REAL PEOPLE: TECH =====
    "Elon Musk": {
        1:1, 2:1, 3:1, 4:1,
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:0, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:0, 58:0, 59:1, 60:0,  # tech
    },
    "Mark Zuckerberg": {
        1:1, 2:1, 3:1, 4:0,
        5:1, 6:0, 7:0, 8:0, 9:0, 10:0,  # Social Network movie
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:0, 58:0, 59:1, 60:0,
    },
    "Bill Gates": {
        1:1, 2:1, 3:1, 4:1,
        5:0, 6:0, 7:0, 8:0, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:0, 27:0, 28:0, 29:0, 30:0,  # glasses
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:0, 58:0, 59:1, 60:0,
    },
    "Steve Jobs": {
        1:1, 2:1, 3:0, 4:1,  # deceased
        5:1, 6:0, 7:0, 8:0, 9:1, 10:0,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:1, 27:0, 28:0, 29:0, 30:0,  # glasses, had beard later
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:0, 59:1, 60:1,
    },

    # ===== REAL PEOPLE: SCIENTISTS =====
    "Albert Einstein": {
        1:1, 2:1, 3:0, 4:1,  # deceased
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:1,  # wild white hair
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:1,  # German/European then American
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:0, 59:1, 60:1,
    },
    "Stephen Hawking": {
        1:1, 2:1, 3:0, 4:1,  # deceased
        5:1, 6:1, 7:0, 8:0, 9:1, 10:0,
        11:1, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,  # UK
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:0, 59:1, 60:1,
    },

    # ===== REAL PEOPLE: ENTERTAINERS =====
    "Taylor Swift": {
        1:1, 2:0, 3:1, 4:0,  # female
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:1, 15:0, 16:0, 17:1,  # musician
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:0, 58:0, 59:0, 60:0,
    },
    "Shah Rukh Khan": {
        1:1, 2:1, 3:1, 4:1,
        5:1, 6:1, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:1, 16:0, 17:1,  # actor
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:1, 50:0, 51:0,  # India
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:0,
    },
    "MrBeast": {
        1:1, 2:1, 3:1, 4:0,
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:1, 17:1,  # YouTuber
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:0,
        55:0, 56:0, 57:0, 58:0, 59:1, 60:0,
    },
    "PewDiePie": {
        1:1, 2:1, 3:1, 4:0,
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:1, 17:1,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:1,  # Swedish
        52:1, 53:1, 54:0,
        55:1, 56:0, 57:0, 58:0, 59:1, 60:0,
    },
    "Dwayne Johnson": {
        1:1, 2:1, 3:1, 4:1,
        5:1, 6:0, 7:0, 8:1, 9:0, 10:0,
        11:0, 12:0, 13:1, 14:0, 15:1, 16:1, 17:1,  # wrestler + actor + YouTuber
        18:0, 19:0, 20:0, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:1, 28:0, 29:0, 30:0,  # bald
        31:0, 32:1, 33:0, 34:0, 35:0,  # very strong
        36:0, 37:1, 38:1, 39:0, 40:0, 41:0, 42:0, 43:0,  # DC (Black Adam), Disney (Moana)
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:1, 54:1,
        55:0, 56:0, 57:1, 58:1, 59:0, 60:0,
    },
    "Leonardo DiCaprio": {
        1:1, 2:1, 3:1, 4:1,
        5:1, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:1, 16:0, 17:0,  # actor
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:1, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:0, 58:1, 59:0, 60:0,
    },

    # ===== LEADERS =====
    "Narendra Modi": {
        1:1, 2:1, 3:1, 4:1,
        5:0, 6:0, 7:0, 8:0, 9:0, 10:0,
        11:0, 12:1, 13:0, 14:0, 15:0, 16:0, 17:0,  # politician
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:1, 27:0, 28:0, 29:0, 30:0,  # glasses, beard
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:0, 47:0,
        48:0, 49:1, 50:0, 51:0,  # India
        52:1, 53:0, 54:0,
        55:0, 56:0, 57:1, 58:0, 59:0, 60:1,
    },
    "Barack Obama": {
        1:1, 2:1, 3:1, 4:1,
        5:0, 6:0, 7:0, 8:0, 9:1, 10:0,
        11:0, 12:1, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:1, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:0, 59:0, 60:0,
    },
    "Mahatma Gandhi": {
        1:1, 2:1, 3:0, 4:1,  # deceased
        5:1, 6:0, 7:0, 8:0, 9:1, 10:0,
        11:0, 12:1, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:0, 20:0, 21:0, 22:0, 23:0, 24:0,
        25:1, 26:0, 27:1, 28:0, 29:0, 30:0,  # glasses, bald
        31:0, 32:0, 33:0, 34:0, 35:1,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:0, 49:1, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },

    # ===== VIDEO GAME CHARACTERS =====
    "Mario": {
        1:0, 2:1, 3:1, 4:2,
        5:1, 6:1, 7:0, 8:1, 9:0, 10:1,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:1, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:0, 30:0,
        31:0, 32:1, 33:0, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:1, 45:0, 46:1, 47:0,
        48:0, 49:0, 50:1, 51:1,  # Italian plumber made by Japan
        52:1, 53:1, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:0, 60:0,
    },
    "Kratos": {
        1:0, 2:1, 3:1, 4:1,
        5:0, 6:0, 7:0, 8:1, 9:0, 10:0,  # primarily video game
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:0, 19:2, 20:1, 21:1, 22:0, 23:0, 24:0,  # god-killer, antihero
        25:0, 26:1, 27:1, 28:0, 29:0, 30:0,  # beard, bald
        31:0, 32:1, 33:1, 34:0, 35:0,
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:2, 47:0,
        48:0, 49:0, 50:0, 51:1,  # Greek/Norse mythology
        52:1, 53:0, 54:0,
        55:1, 56:0, 57:1, 58:1, 59:0, 60:1,
    },
    "Master Chief": {
        1:0, 2:1, 3:1, 4:2,
        5:0, 6:1, 7:0, 8:1, 9:1, 10:0,
        11:0, 12:0, 13:0, 14:0, 15:0, 16:0, 17:0,
        18:1, 19:0, 20:0, 21:1, 22:0, 23:0, 24:0,
        25:0, 26:0, 27:0, 28:0, 29:1, 30:0,  # helmet
        31:0, 32:1, 33:0, 34:1, 35:1,  # guns, enhanced soldier
        36:0, 37:0, 38:0, 39:0, 40:0, 41:0, 42:0, 43:0,
        44:0, 45:1, 46:1, 47:0,
        48:0, 49:0, 50:0, 51:0,
        52:1, 53:0, 54:0,
        55:1, 56:1, 57:1, 58:1, 59:1, 60:1,
    },
}

# Insert answer matrix
print(f"Inserting answer matrix for {len(answer_matrix)} characters...")
insert_count = 0

for char_name, answers in answer_matrix.items():
    if char_name not in char_ids:
        print(f"  WARNING: Character '{char_name}' not found in DB, skipping.")
        continue

    cid = char_ids[char_name]

    for q_index, ans_value in answers.items():
        if q_index not in question_ids:
            continue

        qid = question_ids[q_index]

        cursor.execute(
            """
            INSERT INTO character_answers (character_id, question_id, answer)
            VALUES (%s, %s, %s)
            ON CONFLICT (character_id, question_id) DO UPDATE SET answer = %s
            """,
            (cid, qid, ans_value, ans_value),
        )
        insert_count += 1

conn.commit()
print(f"{insert_count} answers inserted.")


# =========================================
# DONE
# =========================================
cursor.close()
conn.close()

print("\n[OK] Database seeding complete!")
print(f"   Characters: {len(characters)}")
print(f"   Questions:  {len(questions)}")
print(f"   Answers:    {insert_count}")