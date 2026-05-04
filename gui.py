import tkinter as tk
from threading import Thread
import time
from tracker import get_active_window
from database import save_activity
import sqlite3

running = False

def start_tracking():
    global running
    running = True
    Thread(target=track).start()

def stop_tracking():
    global running
    running = False

def track():
    current_window = None
    start_time = time.time()

    while running:
        window = get_active_window()

        if window != current_window:
            end_time = time.time()

            if current_window:
                duration = end_time - start_time
                save_activity(current_window, duration)

            current_window = window
            start_time = time.time()

        time.sleep(2)

def show_report():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    cursor.execute("SELECT app, SUM(duration) FROM activity GROUP BY app")
    data = cursor.fetchall()

    report_text.delete(1.0, tk.END)

    for app, t in data:
        report_text.insert(tk.END, f"{app}: {round(t/60,2)} min\n")


# GUI Design
root = tk.Tk()
root.title("PY.Tracker Aryan")
root.geometry("400x400")

tk.Label(root, text="Productivity Tracker", font=("Arial", 16)).pack(pady=10)

tk.Button(root, text="Start Tracking", command=start_tracking, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Stop Tracking", command=stop_tracking, bg="red", fg="white").pack(pady=5)
tk.Button(root, text="Show Report", command=show_report).pack(pady=5)

report_text = tk.Text(root, height=15, width=40)
report_text.pack(pady=10)

root.mainloop()