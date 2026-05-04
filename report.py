import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("SELECT app, SUM(duration) FROM activity GROUP BY app")
data = cursor.fetchall()

for app, time_spent in data:
    print(f"{app}: {round(time_spent/60,2)} minutes")