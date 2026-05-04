import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS activity (
    app TEXT,
    duration REAL
)
""")

def save_activity(app, duration):
    cursor.execute("INSERT INTO activity VALUES (?, ?)", (app, duration))
    conn.commit()