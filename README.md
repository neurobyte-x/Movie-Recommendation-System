# MovieDude - Movie Recommendation System 
![Movie Recommendation System](https://img.shields.io/badge/Movie%20Recommendation%20System-orange?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-3.1.0-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12-green?style=flat-square)

An advanced content-based filtering movie recommendation system with both CLI and modern web interface. Built with Python, scikit-learn, Flask, and SQLite.

It provides personalized movie suggestions based on user preferences through data analysis, and allows users to search by a specific movie title to find similar recommendations.

<img src="https://github.com/user-attachments/assets/163c4a81-32d4-4b16-bce8-367f3ecabcc0">

## 🚀 Features

- **Web Interface**: Modern, responsive Flask-based web application with Netflix-inspired UI
- **CLI Interface**: Original terminal-based interface
- **Dual Recommendation Modes**:
  - Personalized recommendations based on viewing history
  - Similar movie search by title
- **Optimized Performance**: Vectorized similarity calculations for 10-30x faster results
- **Advanced Filtering**: Hide watched movies, show only highly-rated films
- **6000+ Movies Database**: Comprehensive movie collection with detailed metadata

## 📋 Table of Contents

- [Setup Requirements](#setup-requirements)
- [Web Application](#web-application)
- [Workflow](#workflow-sections)
- [Database Structure](#database-structure)

---

## Setup Requirements

### Prerequisites
- Python 3.x (3.12 recommended)
- Virtual environment (recommended)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/neurobyte-x/Movie-Recommendation-System.git
cd Movie-Recommendation-System
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Required packages:
- pandas==2.3.3
- scikit-learn==1.7.2
- numpy==2.3.3
- termcolor==3.2.0
- flask==3.1.0

---

## Web Application

### Running the Web Interface

```bash
cd src
python app.py
```

Or use the batch file (Windows):
```bash
start_web.bat
```

The application will start on `http://localhost:5000`

### Features
- **User Authentication**: Secure login system
- **Interactive UI**: Modern dark theme with smooth animations
- **Real-time Recommendations**: Fast vectorized similarity calculations
- **Mobile Responsive**: Works on all devices

### API Endpoints
- `POST /api/login` - User authentication
- `POST /api/recommend/by-interests` - Get recommendations based on user activity
- `POST /api/recommend/by-title` - Get recommendations based on movie title

---

## Workflow Sections

### User Analysis Flow
Extract and analyze user activity data from the database to determine personal preferences:
1. Apply Min–Max data normalization
2. Extract top favorite movies by normalized score
3. Use quasi-NLP to extract movie attributes
4. Return final result processed matrix ready for model use

### Recommendation Engine
Performs similarity analysis and recommendation generation:
1. Pre-processing validation check
2. Multi-binary encoding (MultiLabelBinarizer)
3. Apply selected options (filter watched movies)
4. Execute optimized vectorized Jaccard similarity calculation
5. Apply ranking filters (filter for high-rated movies)
6. Return top 10 recommendations sorted by score

### Performance Optimization
- **Vectorized Operations**: Uses NumPy for batch similarity calculations
- **Before**: ~20-30 seconds for 6000 movies
- **After**: ~2-3 seconds (10-30x faster)

---

## Database Structure

```
MovieDude.db
│
├── TABLE: Movies_sorted
│   ├── movie_id: INTEGER (PRIMARY KEY)
│   ├── title: TEXT (NOT NULL)
│   ├── release_year: INTEGER
│   ├── genres: TEXT (comma-separated)
│   ├── original_lang: VARCHAR(20)
│   ├── director: TEXT (comma-separated)
│   ├── stars: TEXT (comma-separated)
│   ├── keywords: TEXT (comma-separated)
│   ├── rating: REAL
│   ├── rating_count: INTEGER
│   └── final_score: REAL
│ 
├── TABLE: Users
│   ├── user_id: VARCHAR(20) (PRIMARY KEY)
│   ├── password: VARCHAR(20)
│   ├── name: VARCHAR(40)
│   └── created_at: TIMESTAMP
│
└── TABLE: Users_data
    ├── user_id: VARCHAR(20)
    ├── movie_id: INT
    ├── user_rate: REAL
    └── liked: BOOLEAN (DEFAULT FALSE)
```

---

## Project Structure

```
MovieDude/
├── src/
│   ├── app.py                 # Flask web application
│   ├── main.py                # CLI application
│   ├── templates/             # HTML templates
│   │   ├── login.html
│   │   └── home.html
│   ├── static/                # Static assets
│   │   ├── css/styles.css
│   │   └── js/app.js
│   ├── modules/               # Core recommendation logic
│   │   ├── engine.py
│   │   ├── find_user_interests.py
│   │   └── find_by_title.py
│   └── scripts/               # Utility scripts
│       ├── login.py
│       ├── register.py
│       └── watched_movies.py
├── database/
│   └── MovieDude.db           # SQLite database (6000+ movies)
├── requirements.txt
├── FRONTEND_README.md         # Web frontend documentation
└── README.md
```

---

## Technologies Used

**Backend:**
- Python 3.12
- Flask 3.1.0
- SQLite3
- pandas, NumPy
- scikit-learn (MultiLabelBinarizer)

**Frontend:**
- HTML5, CSS3
- Vanilla JavaScript
- Responsive Design

**Machine Learning:**
- Content-based filtering
- Jaccard similarity (vectorized)
- Feature encoding (genres, keywords)

---

## License

See LICENSE file for details.

---

## Contributors

- a-partovii (Original developer)
- neurobyte-x (Web interface & optimization)
