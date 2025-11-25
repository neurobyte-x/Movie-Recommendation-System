import sqlite3

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

# Check tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
print('Tables:', [row[0] for row in cursor.fetchall()])

# Check sample titles
cursor.execute('SELECT title FROM Movies_sorted LIMIT 10')
print('\nSample titles:')
for row in cursor.fetchall():
    print(f'  - {row[0]}')

# Check columns in Movies_sorted
cursor.execute('PRAGMA table_info(Movies_sorted)')
print('\nColumns in Movies_sorted:')
for row in cursor.fetchall():
    print(f'  - {row[1]} ({row[2]})')

conn.close()
