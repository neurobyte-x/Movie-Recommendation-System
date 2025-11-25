from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import sqlite3
import sys
import os

# Add the current directory to sys.path to import local modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.engine import recommender_movies
from modules.find_user_interests import find_user_interests
from modules.find_by_title import find_by_title

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

# Database path
DB_PATH = r"D:\ML_project\MovieDude\database\MovieDude.db"

@app.route('/')
def index():
    """Redirect to login page"""
    if 'user_id' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))

@app.route('/login')
def login():
    """Render login page"""
    return render_template('login.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    """Handle login API request"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', '').strip()
        password = data.get('password', '').strip()
        
        if not user_id or not password:
            return jsonify({'success': False, 'message': 'User ID and password are required'}), 400
        
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM Users WHERE user_id = ?", (user_id,))
        user = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if not user:
            return jsonify({'success': False, 'message': 'Username not found'}), 404
        elif user['password'] != password:
            return jsonify({'success': False, 'message': 'Incorrect password'}), 401
        else:
            session['user_id'] = user_id
            session['user_name'] = user['name']
            return jsonify({
                'success': True, 
                'message': 'Login successful',
                'user_name': user['name']
            }), 200
            
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/home')
def home():
    """Render home page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', user_name=session.get('user_name', 'User'))

@app.route('/logout')
def logout():
    """Handle logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/api/recommend/by-interests', methods=['POST'])
def recommend_by_interests():
    """Get recommendations based on user interests"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        user_id = session['user_id']
        data = request.get_json()
        filter_watched = data.get('filter_watched', True)
        filter_top_rank = data.get('filter_top_rank', True)
        
        # Get user interests
        user_interests = find_user_interests(DB_PATH, user_id)
        
        if not user_interests[0] and not user_interests[1]:
            return jsonify({
                'success': False, 
                'message': 'No activity found. Please rate some movies first.'
            }), 404
        
        # Get recommendations
        conn = sqlite3.connect(DB_PATH)
        import pandas as pd
        import numpy as np
        from sklearn.preprocessing import MultiLabelBinarizer
        from sklearn.metrics import jaccard_score
        from scripts.watched_movies import catch_watched_movies
        
        df = pd.read_sql("SELECT * FROM Movies_sorted", conn)
        
        # Store original genres for display
        df['genres_original'] = df['genres']
        
        # Preprocess features
        features = ["genres", "keywords"]
        for col in features:
            df[col] = df[col].fillna("").str.lower().str.strip().str.split(",")
            df[col] = df[col].apply(lambda x: [item.strip() for item in x if item.strip()])
        
        # Binarization encoding
        encoders = {}
        encoded_features = []
        for col in features:
            mlb = MultiLabelBinarizer()
            encoded = mlb.fit_transform(df[col])
            encoded_features.append(encoded)
            encoders[col] = mlb
        
        X = np.hstack(encoded_features)
        
        user_vector = np.hstack([
            encoders[features[i]].transform([user_interests[i]]) for i in range(len(features))
        ]).flatten()
        
        # filter watched movies(if true)
        if filter_watched:
            watched_movies = catch_watched_movies(DB_PATH, user_id) if filter_watched else []
            df = df[~df["movie_id"].isin(watched_movies)]
            X = X[df.index]
        
        # Vectorized Jaccard similarity calculation (much faster than loop)
        # Jaccard = intersection / union
        intersection = (X * user_vector).sum(axis=1)
        union = ((X + user_vector) > 0).sum(axis=1)
        similarities = np.where(union > 0, intersection / union, 0)
        
        df.loc[df.index, "similarity"] = similarities
        
        # Get top 25 similar movies, then sort by final_score(if True) and show top 10 by those score
        top_list = df.sort_values(by="similarity", ascending=False).head(25)
        if filter_top_rank:
            top_list = top_list.sort_values(by="final_score", ascending=False).head(10)
        top_list = top_list.head(10)
        
        # Convert to list of dictionaries
        recommendations = []
        for _, row in top_list.iterrows():
            recommendations.append({
                'title': row['title'],
                'year': int(row['release_year']) if pd.notna(row['release_year']) else None,
                'genres': row['genres_original'] if pd.notna(row['genres_original']) else '',
                'rating': float(row['rating']) if pd.notna(row['rating']) else None,
                'similarity': float(row['similarity'])
            })
        
        conn.close()
        
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'user_interests': {
                'genres': user_interests[0],
                'keywords': user_interests[1]
            }
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/recommend/by-title', methods=['POST'])
def recommend_by_title():
    """Get recommendations based on movie title"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        user_id = session['user_id']
        data = request.get_json()
        title_query = data.get('title', '').strip()
        filter_watched = data.get('filter_watched', True)
        filter_top_rank = data.get('filter_top_rank', True)
        
        print(f"[DEBUG] Searching for movie: '{title_query}'")
        
        if not title_query:
            return jsonify({'success': False, 'message': 'Movie title is required'}), 400
        
        # Find movie by title
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        query = """
        SELECT genres, keywords
        FROM Movies_sorted
        WHERE title LIKE ?
        COLLATE NOCASE
        LIMIT 1
        """
        cursor.execute(query, (f"%{title_query}%",))
        result = cursor.fetchone()
        
        if not result:
            print(f"[DEBUG] Movie not found: '{title_query}'")
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'message': 'Movie not found'}), 404
        
        print("[DEBUG] Found movie, processing features...")
        genres_raw, keywords_raw = result
        genres = [g.strip().lower() for g in genres_raw.split(',') if g.strip()]
        keywords = [k.strip().lower() for k in keywords_raw.split(',') if k.strip()] if keywords_raw else []
        movie_features = [genres, keywords]
        print(f"[DEBUG] Genres: {len(genres)}, Keywords: {len(keywords)}")
        
        cursor.close()
        
        # Get recommendations
        import pandas as pd
        import numpy as np
        from sklearn.preprocessing import MultiLabelBinarizer
        from scripts.watched_movies import catch_watched_movies
        
        df = pd.read_sql("SELECT * FROM Movies_sorted", conn)
        
        # Store original genres for display
        df['genres_original'] = df['genres']
        
        # Preprocess features
        features = ["genres", "keywords"]
        for col in features:
            df[col] = df[col].fillna("").str.lower().str.strip().str.split(",")
            df[col] = df[col].apply(lambda x: [item.strip() for item in x if item.strip()])
        
        # Binarization encoding
        encoders = {}
        encoded_features = []
        for col in features:
            mlb = MultiLabelBinarizer()
            encoded = mlb.fit_transform(df[col])
            encoded_features.append(encoded)
            encoders[col] = mlb
        
        X = np.hstack(encoded_features)
        
        user_vector = np.hstack([
            encoders[features[i]].transform([movie_features[i]]) for i in range(len(features))
        ]).flatten()
        
        # filter watched movies(if true)
        if filter_watched:
            watched_movies = catch_watched_movies(DB_PATH, user_id) if filter_watched else []
            df = df[~df["movie_id"].isin(watched_movies)]
            X = X[df.index]
        
        # Vectorized Jaccard similarity calculation (much faster than loop)
        # Jaccard = intersection / union
        intersection = (X * user_vector).sum(axis=1)
        union = ((X + user_vector) > 0).sum(axis=1)
        similarities = np.where(union > 0, intersection / union, 0)
        
        df.loc[df.index, "similarity"] = similarities
        
        # Get top 25 similar movies, then sort by final_score(if True) and show top 10 by those score
        top_list = df.sort_values(by="similarity", ascending=False).head(25)
        if filter_top_rank:
            top_list = top_list.sort_values(by="final_score", ascending=False).head(10)
        top_list = top_list.head(10)
        
        print(f"[DEBUG] Found {len(top_list)} recommendations")
        
        # Convert to list of dictionaries
        recommendations = []
        for _, row in top_list.iterrows():
            recommendations.append({
                'title': row['title'],
                'year': int(row['release_year']) if pd.notna(row['release_year']) else None,
                'genres': row['genres_original'] if pd.notna(row['genres_original']) else '',
                'rating': float(row['rating']) if pd.notna(row['rating']) else None,
                'similarity': float(row['similarity'])
            })
        
        conn.close()
        
        print(f"[DEBUG] Returning {len(recommendations)} recommendations for '{title_query}'")
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'search_query': title_query
        }), 200
        
    except Exception as e:
        print(f"[ERROR] Exception in recommend_by_title: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
