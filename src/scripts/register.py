import sqlite3
from datetime import datetime

def register_user(db_file):
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    user_id = input("Enter new user ID: ").strip()
    password = input("Enter password: ").strip()
    name = input("Enter your name: ").strip()

    try:
        cursor.execute("INSERT INTO Users (user_id, password, name) VALUES (?, ?, ?)", (user_id, password, name))
        conn.commit()
        print("✅ User registered successfully!")
    except sqlite3.IntegrityError:
        print("❌ User ID already exists.")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    db_path = r"D:\ML_project\MovieDude\database\MovieDude.db"
    register_user(db_path)