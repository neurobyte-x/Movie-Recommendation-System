# MovieDude - Complete Project Overview

## Project Description

MovieDude is a content-based filtering movie recommendation system that provides personalized movie suggestions using machine learning techniques. The system analyzes movie attributes (genres, keywords) and user preferences to find similar movies using Jaccard similarity scoring.

---

## 🎯 Key Features

### Backend (Machine Learning)
- **Content-Based Filtering**: Uses movie genres and keywords for recommendations
- **Jaccard Similarity**: Calculates similarity scores between movies using vectorized operations
- **Multi-Label Binary Encoding**: Efficiently encodes categorical features
- **User Activity Analysis**: Analyzes user ratings and likes using Min-Max normalization
- **Filtering Options**: 
  - Filter out already watched movies
  - Prioritize highly-rated movies
- **Database**: SQLite with 6,000+ movies

### Frontend (Web Application)
- **Modern UI**: Netflix-inspired dark theme with gradient effects
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Two Recommendation Modes**:
  1. **By User Activities**: Personalized recommendations based on viewing history
  2. **By Movie Title**: Find similar movies to a specific title
- **Real-time Results**: Fast recommendations with loading indicators
- **User Authentication**: Secure login system with session management

---

## 📁 Project Structure

```
MovieDude/
│
├── LICENSE
├── README.md                      # Original project documentation
├── FRONTEND_README.md             # Web frontend documentation
├── PROJECT_OVERVIEW.md            # This file - complete overview
├── requirements.txt               # Python dependencies
├── start_web.bat                  # Windows batch file to start server
│
├── database/
│   ├── MovieDude.db              # SQLite database (6,000 movies)
│   ├── Raw-dataset_Kaggle(Linux).desktop
│   └── Raw-dataset_Kaggle(Windows).url
│
└── src/
    ├── main.py                   # Original CLI version
    ├── app.py                    # Flask web application (NEW)
    │
    ├── templates/                # HTML templates (NEW)
    │   ├── login.html           # Login page
    │   └── home.html            # Main application page
    │
    ├── static/                   # Static assets (NEW)
    │   ├── css/
    │   │   └── styles.css       # Application styles
    │   └── js/
    │       └── app.js           # Frontend JavaScript
    │
    ├── modules/                  # Core recommendation engine
    │   ├── __init__.py
    │   ├── engine.py            # Recommendation engine
    │   ├── find_by_title.py     # Search by movie title
    │   └── find_user_interests.py  # Analyze user preferences
    │
    └── scripts/                  # Utility scripts
        ├── login.py             # CLI login functionality
        ├── register.py          # User registration
        └── watched_movies.py    # Fetch watched movies
```

---

## 🗄️ Database Structure

### Tables

#### 1. Movies_sorted (Main table - 6,000 records)
```sql
movie_id         INTEGER PRIMARY KEY
title            TEXT NOT NULL
release_year     INTEGER
genres           TEXT (comma-separated: "Action, Science Fiction")
original_lang    VARCHAR(20)
director         TEXT (comma-separated)
stars            TEXT (comma-separated)
keywords         TEXT (comma-separated)
rating           REAL (0-10 scale)
rating_count     INTEGER
final_score      REAL (calculated score)
```

#### 2. Users
```sql
user_id          VARCHAR(20) PRIMARY KEY
password         VARCHAR(20)
name             VARCHAR(40)
created_at       TIMESTAMP
```

#### 3. Users_data
```sql
user_id          VARCHAR(20) (Foreign Key)
movie_id         INT (Foreign Key)
user_rate        REAL
liked            BOOLEAN (DEFAULT FALSE)
```

---

## 🔧 Technologies Used

### Backend
- **Python 3.x**
- **Flask 3.1.0** - Web framework
- **pandas 2.3.3** - Data manipulation
- **scikit-learn 1.7.2** - Machine learning (MultiLabelBinarizer)
- **numpy 2.3.3** - Numerical computations
- **SQLite3** - Database
- **termcolor 3.2.0** - CLI colored output

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with modern features (Grid, Flexbox, animations)
- **Vanilla JavaScript** - Interactivity and AJAX calls
- **Fetch API** - HTTP requests

---

## 🚀 Setup & Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Web Application

```bash
cd src
python app.py
```

The server will start at `http://localhost:5000`

### 3. Run the CLI Version (Original)

```bash
cd src
python main.py
```

---

## 💻 How to Use

### Web Interface

1. **Login**
   - Open browser to `http://localhost:5000`
   - Enter credentials (e.g., User ID: `1101`, Password: `0323`)

2. **Get Recommendations by Activities**
   - Click "Based on Your Activities"
   - Select filter options
   - Click "Get Recommendations"
   - View personalized results based on your watch history

3. **Find Similar Movies**
   - Click "Similar to a Movie"
   - Enter movie title (e.g., "Matrix", "Inception", "Interstellar")
   - Select filter options
   - Click "Find Similar Movies"
   - View top 10 similar movies with match scores

### Available User Accounts
- User ID: `a-partovii`, Password: `11112222`, Name: Ashkan Partovi
- User ID: `smo013`, Password: `13811030`, Name: Mohammad Ostovar
- User ID: `1101`, Password: `0323`, Name: Sooraj

---

## 🧠 Algorithm Workflow

### 1. User Interest Analysis (by-interests endpoint)

1. **Query user activity** from Users_data table
2. **Normalize ratings** using Min-Max scaling (0-1 range)
3. **Calculate weighted score**: 75% rating + 25% liked status
4. **Extract top genres & keywords** from user's top-rated movies
5. **Return** top 6 genres and top 10 keywords

### 2. Recommendation Engine

1. **Load all movies** from database into DataFrame
2. **Store original genres** for display (before processing)
3. **Preprocess features**:
   - Split comma-separated strings
   - Convert to lowercase
   - Remove whitespace
4. **Multi-Label Binary Encoding**:
   - Convert genres list → binary vector
   - Convert keywords list → binary vector
   - Stack vectors horizontally
5. **Create user/query vector** from input features
6. **Filter watched movies** (optional)
7. **Calculate Jaccard Similarity** (vectorized):
   ```
   intersection = (X * user_vector).sum(axis=1)
   union = ((X + user_vector) > 0).sum(axis=1)
   similarity = intersection / union
   ```
8. **Sort by similarity** and get top 25
9. **Sort by rating** (optional) and get top 10
10. **Return results** with original genre formatting

---

## 🎨 API Endpoints

### POST /api/login
Login user and create session

**Request:**
```json
{
  "user_id": "1101",
  "password": "0323"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Login successful",
  "user_name": "Sooraj"
}
```

### POST /api/recommend/by-interests
Get recommendations based on user viewing history

**Request:**
```json
{
  "filter_watched": true,
  "filter_top_rank": true
}
```

**Response:**
```json
{
  "success": true,
  "recommendations": [
    {
      "title": "Inception",
      "year": 2010,
      "genres": "Action, Science Fiction, Adventure",
      "rating": 8.364,
      "similarity": 0.8756
    }
  ],
  "user_interests": {
    "genres": ["action", "science fiction", "adventure"],
    "keywords": ["rescue", "mission", "dream"]
  }
}
```

### POST /api/recommend/by-title
Find similar movies by title

**Request:**
```json
{
  "title": "matrix",
  "filter_watched": true,
  "filter_top_rank": true
}
```

**Response:**
```json
{
  "success": true,
  "recommendations": [...],
  "search_query": "matrix"
}
```

---

## ⚡ Performance Optimizations

### Problem
- Original implementation: 20-30 seconds per search
- Cause: Python loop calculating Jaccard similarity for 6,000 movies

### Solution
- Vectorized NumPy operations
- Batch calculation of intersection/union
- Result: **10-30x faster** (~2-3 seconds per search)

### Before (Slow):
```python
similarities = [jaccard_score(user_vector, X[i]) for i in range(len(X))]
```

### After (Fast):
```python
intersection = (X * user_vector).sum(axis=1)
union = ((X + user_vector) > 0).sum(axis=1)
similarities = np.where(union > 0, intersection / union, 0)
```

---

## 🎬 Example Recommendations

### For "The Matrix"
1. The Matrix Reloaded (39% match)
2. The Matrix Revolutions (33% match)
3. The Animatrix (25% match)
4. Ghost in the Shell (17% match)
5. Alita: Battle Angel (15% match)

### For "Inception"
1. Interstellar (similar director, themes)
2. The Prestige (Christopher Nolan)
3. Shutter Island (psychological thriller)
4. The Fountain (mind-bending)
5. Paprika (dream themes)

---

## 🔐 Security Notes

⚠️ **For Development Only**
- Passwords stored in plain text (NOT production-ready)
- Session secret key needs to be changed
- No input sanitization
- No rate limiting
- Debug mode enabled

**For Production:**
- Use password hashing (bcrypt, argon2)
- Implement HTTPS
- Add CSRF protection
- Use environment variables for secrets
- Add rate limiting
- Implement proper error handling

---

## 🐛 Known Issues & Fixes

### Issue 1: Button Not Working
**Symptom**: "Find Similar Movies" button appears frozen

**Cause**: JavaScript `event` parameter not passed to onclick handler

**Fix**: Updated HTML to pass event:
```html
<button onclick="getRecommendationsByTitle(event)">
```

### Issue 2: Genres Not Displaying
**Symptom**: Genres showing as arrays instead of strings

**Cause**: Displaying processed data instead of original format

**Fix**: Store original genres before processing:
```python
df['genres_original'] = df['genres']
```

---

## 📊 Statistics

- **Total Movies**: 6,000
- **Average Processing Time**: 2-3 seconds
- **Recommendation Accuracy**: Content-based (no explicit accuracy metric)
- **Users in Demo**: 3
- **Features Used**: Genres + Keywords (~50-100 unique values each)

---

## 🚧 Future Enhancements

1. **Collaborative Filtering**: Combine with user-user similarity
2. **Hybrid Approach**: Mix content and collaborative filtering
3. **Movie Posters**: Add images using TMDB API
4. **Advanced Filters**: Year range, rating threshold, language
5. **User Profiles**: View and edit watch history
6. **Social Features**: Share recommendations, reviews
7. **Performance**: Cache recommendations, add Redis
8. **Mobile App**: React Native or Flutter version
9. **Admin Panel**: Manage users and movies
10. **Analytics**: Track popular movies, user behavior

---

## 📝 License

See LICENSE file in repository.

---

## 👥 Contributors

- **Ashkan Partovi** (a-partovii) - Project Owner
- **Mohammad Ostovar** (smo013)
- **Sooraj** (1101)

---

## 📞 Support

For issues or questions, please refer to the GitHub repository or contact the project maintainers.

---

**Last Updated**: November 25, 2025
