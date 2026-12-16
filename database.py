import os
import sqlite3

DB_PATH = os.getenv("DB_PATH", "tasks.db")
def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        cursor=conn.cursor()
        cursor.execute("""
                          CREATE TABLE IF NOT EXISTS tasks (
                              id INTEGER PRIMARY KEY AUTOINCREMENT,
                              task TEXT NOT NULL
                           )
                       """)
        conn.commit()
init_db()
