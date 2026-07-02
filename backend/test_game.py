import urllib.request
import urllib.parse
import json
import sys

base_url = 'http://127.0.0.1:8000'

def request(method, path, data=None):
    url = base_url + path
    req = urllib.request.Request(url, method=method)
    if data is not None:
        req.add_header('Content-Type', 'application/json')
        req.data = json.dumps(data).encode('utf-8')
    try:
        res = urllib.request.urlopen(req)
        return json.loads(res.read())
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.read().decode()}")
        sys.exit(1)

print("1. Starting game...")
start_res = request("GET", "/start")
print("Start Response:", start_res)
session_id = start_res["session_id"]
question_id = start_res["question_id"]

print("\n2. Answering questions (simulating answering '4' (Don't Know))...")
for i in range(30):
    ans_res = request("POST", "/answer", {"session_id": session_id, "question_id": question_id, "answer": 4})
    qnum = ans_res.get("question_number")
    conf = ans_res.get("confidence")
    print(f"Q{qnum}: Confidence={conf}%")
    if "guess" in ans_res:
        print("Guess made!", ans_res["guess"])
        break
    question_id = ans_res["question_id"]

print("\n3. Testing Leaderboard...")
request("POST", "/leaderboard", {"player": "TestBot", "win": True})
lb_res = request("GET", "/leaderboard")
print("Leaderboard:", lb_res)

print("\n4. Testing Teach...")
teach_res = request("POST", "/teach", {"name": "TestChar", "description": "A character for testing"})
print("Teach:", teach_res)
print("\nAll tests passed successfully!")
