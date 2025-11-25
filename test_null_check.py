import sqlite3

conn = sqlite3.connect(r'D:\ML_project\MovieDude\database\MovieDude.db')
cursor = conn.cursor()

test_movies = ["interstellar", "godfather"]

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
        title, genres_raw, keywords_raw = result
        print(f"\nMovie: {title}")
        print(f"Genres Raw Type: {type(genres_raw)}")
        print(f"Genres Raw Value: '{genres_raw}'")
        print(f"Keywords Raw Type: {type(keywords_raw)}")
        print(f"Keywords Raw Value: '{keywords_raw}'")
        print(f"Keywords is None: {keywords_raw is None}")
        
        # Test splitting
        try:
            genres = [g.strip().lower() for g in genres_raw.split(',') if g.strip()]
            print(f"Genres split OK: {len(genres)} items")
        except Exception as e:
            print(f"ERROR splitting genres: {e}")
        
        try:
            keywords = [k.strip().lower() for k in keywords_raw.split(',') if k.strip()]
            print(f"Keywords split OK: {len(keywords)} items")
        except Exception as e:
            print(f"ERROR splitting keywords: {e}")

conn.close()
