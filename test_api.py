import requests
import json

# Test the Flask API directly
base_url = "http://127.0.0.1:5000"

# Create a session and login
session = requests.Session()

# Login (replace with actual credentials from your database)
login_response = session.post(f"{base_url}/api/login", json={
    "user_id": "test_user",  # Replace with actual user ID
    "password": "test_pass"   # Replace with actual password
})

print("Login Response:", login_response.status_code)
if login_response.status_code == 200:
    print(json.dumps(login_response.json(), indent=2))
    print()

# Test different movies
test_movies = ["interstellar", "godfather", "matrix", "inception"]

for movie in test_movies:
    print(f"\n{'='*60}")
    print(f"Testing: {movie.upper()}")
    print('='*60)
    
    response = session.post(f"{base_url}/api/recommend/by-title", json={
        "title": movie,
        "filter_watched": True,
        "filter_top_rank": True
    })
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Success: {data.get('success')}")
        
        if data.get('success'):
            print(f"Number of recommendations: {len(data.get('recommendations', []))}")
            print("\nFirst recommendation:")
            if data.get('recommendations'):
                rec = data['recommendations'][0]
                print(f"  Title: {rec.get('title')}")
                print(f"  Year: {rec.get('year')}")
                print(f"  Genres: {rec.get('genres')}")
                print(f"  Rating: {rec.get('rating')}")
                print(f"  Similarity: {rec.get('similarity')}")
        else:
            print(f"Error message: {data.get('message')}")
    else:
        print(f"Error: {response.text[:200]}")
