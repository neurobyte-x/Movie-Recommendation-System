import requests
import json

# Test the API
base_url = "http://127.0.0.1:5000"
session = requests.Session()

# Login first
print("Logging in...")
login_response = session.post(f"{base_url}/api/login", json={
    "user_id": "1101",
    "password": "0323"
})

print(f"Login status: {login_response.status_code}")
if login_response.status_code == 200:
    print(json.dumps(login_response.json(), indent=2))
    
    # Test movie search
    print("\n\nTesting movie search for 'matrix'...")
    response = session.post(f"{base_url}/api/recommend/by-title", json={
        "title": "matrix",
        "filter_watched": True,
        "filter_top_rank": True
    }, timeout=60)
    
    print(f"Search status: {response.status_code}")
    data = response.json()
    print(json.dumps(data, indent=2))
else:
    print("Login failed!")
    print(login_response.text)
