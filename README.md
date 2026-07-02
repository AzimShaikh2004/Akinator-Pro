# Akinator Pro 🧞‍♂️

A modern, highly intelligent web-based Akinator clone built by [Mohammed Azim Ajaz Shaikh](https://github.com/AzimShaikh2004). 

Think of a character, and the Genie will try to read your mind by asking a series of Yes/No questions. 

## ✨ Features
* **Hybrid AI Engine**: Combines a blazing-fast local Bayesian inference engine with a powerful "God Mode" Generative AI (Gemini 1.5 Flash) fallback.
* **Infinite Knowledge**: If the local AI gets stumped, it securely hands over the game context to Gemini, which guesses the character and automatically saves it to the local database. The game gets smarter every time you play!
* **Beautiful UI**: Modern, responsive React frontend with glassmorphism, particle backgrounds, and fluid animations.
* **Leaderboards**: Track the smartest players who can stump the Genie!
* **Freemium Ready**: Built with monetization strategies in mind.

## 🛠️ Tech Stack
* **Frontend**: React, Tailwind CSS
* **Backend**: FastAPI (Python), Uvicorn
* **Database**: PostgreSQL
* **AI Integration**: Google Generative AI (Gemini)

## 🚀 Getting Started

### Prerequisites
- Node.js (v18+)
- Python (3.10+)
- PostgreSQL

### 1. Database Setup
Ensure PostgreSQL is running. Create a database named `akinator_db` and run the scripts in the `database/` folder to create the schema.

### 2. Backend Setup
Navigate to the `backend` directory and install the Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```
Create a `.env` file in the `backend/` directory with your database credentials and API key:
```env
DB_NAME=akinator_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
GEMINI_API_KEY=your_gemini_api_key_here
```
Run the backend server:
```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### 3. Frontend Setup
Navigate to the `frontend` directory and install the Node dependencies:
```bash
cd frontend
npm install
```
Start the React development server:
```bash
npm start
```

## 🔒 Privacy & Security
This project uses `.env` files to store sensitive credentials such as database passwords and API keys. These files are strictly ignored by `.gitignore` to prevent accidental exposure of your private data. Never commit your `.env` files to version control!

## 📝 License
Created by Mohammed Azim Ajaz Shaikh.
