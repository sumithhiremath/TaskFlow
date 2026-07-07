import sqlite3

conn = sqlite3.connect("taskflow.db") # u entered a hospital

cursor = conn.cursor() # here is the doctor who performs surgery cfearting tables

cursor.execute("""
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
""")

conn.commit()

conn.close()