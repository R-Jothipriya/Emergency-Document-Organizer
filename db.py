# db.py
import sqlite3

# Connect to SQLite database (create if not exists)
conn = sqlite3.connect('database.db', check_same_thread=False)
cursor = conn.cursor()

# Users table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
''')

# Documents table
cursor.execute('''
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    number TEXT,
    expiry_date TEXT NOT NULL,
    reminder_before TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
''')

conn.commit()