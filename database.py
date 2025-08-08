import sqlite3

DB_NAME = "learningapp.db"

# Create table if not exists
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS questions (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   topic TEXT,
                   question TEXT,
                   option_a TEXT,
                   option_b TEXT,
                   option_c TEXT,
                   option_d TEXT,
                   correct_answer TEXT
                   )
                   ''')
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS results (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   student_id INTEGER,
                   topic TEXT,
                   score INTEGER,
                   feedback TEXT,
                   FOREIGN KET(student_id) REFERENCES students(id)
                   )
                   ''')
    conn.commit()
    conn.close()

init_db()