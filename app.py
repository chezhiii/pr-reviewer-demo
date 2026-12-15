import sqlite3

API_KEY = "sk-live-secret-998877"

def get_user(user_id, marks):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    total = 0
    for m in marks:
        if m in marks:
            total += m
    return total / len(marks)
