import sqlite3
import sys

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

test_movies = ["interstellar", "godfather", "matrix", "inception"]

print("Testing movie searches:\n")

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
        print(f"✓ FOUND: '{movie}'")
        print(f"  Full Title: {result[0]}")
        print(f"  Genres: {result[1][:80]}...")
        print(f"  Keywords: {result[2][:80] if result[2] else 'None'}...")
        
        # Check if genres and keywords are valid
        genres_raw = result[1]
        keywords_raw = result[2]
        
        genres = [g.strip().lower() for g in genres_raw.split(',') if g.strip()]
        keywords = [k.strip().lower() for k in keywords_raw.split(',') if k.strip()] if keywords_raw else []
        
        print(f"  Processed Genres ({len(genres)}): {genres[:3]}")
        print(f"  Processed Keywords ({len(keywords)}): {keywords[:3]}")
        print()
    else:
        print(f"✗ NOT FOUND: '{movie}'")
        print()

conn.close()
