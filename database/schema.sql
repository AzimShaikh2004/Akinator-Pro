-- =============================================
-- Akinator Pro — Database Schema
-- PostgreSQL 18
-- =============================================

-- Characters table
CREATE TABLE IF NOT EXISTS characters (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    image_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create unique index on name (if not exists already)
CREATE UNIQUE INDEX IF NOT EXISTS idx_characters_name ON characters(name);

-- Questions table
CREATE TABLE IF NOT EXISTS questions (
    id SERIAL PRIMARY KEY,
    question TEXT NOT NULL UNIQUE,
    category VARCHAR(50) DEFAULT 'general',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Character-Question answer matrix
CREATE TABLE IF NOT EXISTS character_answers (
    id SERIAL PRIMARY KEY,
    character_id INTEGER NOT NULL REFERENCES characters(id) ON DELETE CASCADE,
    question_id INTEGER NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
    answer INTEGER NOT NULL CHECK (answer >= 0 AND answer <= 4),
    UNIQUE(character_id, question_id)
);

-- Index for fast lookups
CREATE INDEX IF NOT EXISTS idx_answers_char ON character_answers(character_id);
CREATE INDEX IF NOT EXISTS idx_answers_question ON character_answers(question_id);

-- Leaderboard
CREATE TABLE IF NOT EXISTS leaderboard (
    id SERIAL PRIMARY KEY,
    player_name VARCHAR(100) NOT NULL UNIQUE,
    games_played INTEGER DEFAULT 0,
    wins INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Answer codes reference:
-- 0 = No
-- 1 = Yes
-- 2 = Probably
-- 3 = Probably Not
-- 4 = Don't Know
