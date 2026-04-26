from fastapi import FastAPI
import sqlite3

app = FastAPI()

conn = sqlite3.connect("complaints.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT,
    issue TEXT,
    priority TEXT
)
""")

def classify_issue(text):
    text = text.lower()
    if "voltage" in text or "wire" in text:
        return "Electrical"
    elif "motor" in text or "noise" in text:
        return "Mechanical"
    elif "sensor" in text:
        return "Sensor"
    else:
        return "Unknown"

def assign_priority(text):
    text = text.lower()
    if "fire" in text or "overheat" in text:
        return "High"
    elif "slow" in text:
        return "Medium"
    else:
        return "Low"

@app.post("/analyze")
def analyze(text: str):
    issue = classify_issue(text)
    priority = assign_priority(text)

    cursor.execute(
        "INSERT INTO complaints (text, issue, priority) VALUES (?, ?, ?)",
        (text, issue, priority)
    )
    conn.commit()

    return {
        "issue_type": issue,
        "priority": priority
    }