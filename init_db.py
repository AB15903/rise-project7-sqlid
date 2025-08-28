import sqlite3

# Connect to database (creates if not exists)
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# Insert sample users
cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "admin123"))
cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("user", "user123"))
#cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("demo", "welcome!123"))

conn.commit()
conn.close()

print("✅ Database initialized: users.db")
