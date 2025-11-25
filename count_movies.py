import sqlite3

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM Movies_sorted")
count = cursor.fetchone()[0]
print(f"Total movies in database: {count}")

conn.close()
