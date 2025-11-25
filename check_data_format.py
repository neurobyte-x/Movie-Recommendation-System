import sqlite3

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

# Check actual data format
cursor.execute('SELECT title, genres, keywords FROM Movies_sorted WHERE title LIKE "%Matrix%" LIMIT 1')
print('Matrix data:')
for row in cursor.fetchall():
    print(f'Title: {row[0]}')
    print(f'Genres: {row[1]}')
    print(f'Keywords: {row[2]}')
    print()

cursor.execute('SELECT title, genres, keywords FROM Movies_sorted WHERE title LIKE "%Dark Knight%" LIMIT 1')
print('Dark Knight data:')
for row in cursor.fetchall():
    print(f'Title: {row[0]}')
    print(f'Genres: {row[1]}')
    print(f'Keywords: {row[2]}')

conn.close()
