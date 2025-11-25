import sqlite3

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

# Check users
cursor.execute("SELECT user_id, password, name FROM Users LIMIT 5")
print("Available users:")
for row in cursor.fetchall():
    print(f"  User ID: {row[0]}, Password: {row[1]}, Name: {row[2]}")

conn.close()
