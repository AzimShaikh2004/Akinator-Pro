import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)

def ask_gemini_fallback(answer_history, questions_map):
    """
    Uses Gemini to guess the character based on the user's answers.
    answer_history: list of tuples (question_id, answer_value)
    questions_map: dict of {question_id: question_text}
    """
    if not api_key:
        return None
        
    prompt = "I am playing an Akinator-style guessing game. Based on the following answers, who is the exact character or person I am thinking of? Please respond with ONLY the name of the character/person, nothing else. If you are not sure, guess the most famous possibility.\\n\\n"
    
    for qid, ans in answer_history:
        q_text = questions_map.get(qid, "Unknown question")
        
        # Convert numeric answer to text
        if ans == 1: ans_text = "Yes"
        elif ans == 0: ans_text = "No"
        elif ans == 2: ans_text = "Probably"
        elif ans == 3: ans_text = "Probably Not"
        else: ans_text = "Don't Know"
        
        # Only include useful information (skip Don't Know)
        if ans != 4:
            prompt += f"- {q_text}: {ans_text}\\n"
            
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        guess = response.text.strip()
        
        # Clean up the output in case Gemini is chatty
        if len(guess) > 50:
            return None # Probably not a name
            
        return guess
    except Exception as e:
        print(f"Gemini fallback error: {e}")
        return None
