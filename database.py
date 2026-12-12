import sqlite3
from config import DATABASE

def initialize_database():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                command TEXT,
                response TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_history(command, response):
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            "INSERT INTO history (command, response) VALUES (?, ?)",
            (command, response)
        )

def get_history():
    with sqlite3.connect(DATABASE) as conn:
        return conn.execute(
            "SELECT command, response FROM history ORDER BY id"
        ).fetchall()

def clear_history():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("DELETE FROM history")