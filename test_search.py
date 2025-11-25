import requests
import json

# Test the by-title endpoint with various movies
base_url = "http://127.0.0.1:5000"

# First login
login_data = {
    "user_id": "test_user",
    "password": "test123"
}

session = requests.Session()

# Test login (adjust credentials as needed)
print("Testing login...")
# Note: This will fail if you don't have the right credentials
# but we can test the movie search logic

# Test different movie titles
test_movies = [
    "Matrix",
    "Dark Knight",
    "Inception",
    "Interstellar",
    "Shawshank"
]

print("\nTesting movie title searches in database...")
import sqlite3
conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

for movie in test_movies:
    query = """
    SELECT title, genres, keywords
    FROM Movies_sorted
    WHERE title LIKE ?
    COLLATE NOCASE
    LIMIT 1
    """
    cursor.execute(query, (f"%{movie}%",))
    result = cursor.fetchone()
    
    if result:
        print(f"\n✓ Found '{movie}':")
        print(f"  Title: {result[0]}")
        print(f"  Genres: {result[1]}")
    else:
        print(f"\n✗ '{movie}' not found")

conn.close()
print("\nDatabase search test completed!")
