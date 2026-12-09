import sqlite3
import os

def get_db():
    db_path = os.path.join(os.path.dirname(__file__), "digital_library.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS users
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT UNIQUE, password TEXT)''')
    conn.execute('''CREATE TABLE IF NOT EXISTS books
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT, author TEXT, price TEXT, donor TEXT)''')
    conn.commit()
    conn.close()
