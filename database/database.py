import sqlite3

connection = sqlite3.connect("ctf.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS challenges (
    id TEXT PRIMARY KEY,
    title TEXT,
    category TEXT,
    points INTEGER,
    description TEXT,
    flag TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    total_score INTEGER DEFAULT 0
)
""")

cursor.execute("PRAGMA table_info(users)")
columns = cursor.fetchall()

print("--- Your Current Users Table Columns ---")
for col in columns:
    print(f"Column ID: {col[0]} | Name: {col[1]} | Type: {col[2]}")


connection.commit()

connection.close()

print("Database created successfully")