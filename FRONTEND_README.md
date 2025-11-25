# MovieDude Web Frontend

A modern, responsive web interface for the MovieDude movie recommendation system.

## Features

- **User Authentication**: Secure login system
- **Personalized Recommendations**: Get movie suggestions based on your viewing history
- **Similar Movies Search**: Find movies similar to your favorites
- **Filtering Options**: 
  - Filter out already watched movies
  - Show only highly-rated movies
- **Modern UI**: Clean, Netflix-inspired dark theme
- **Responsive Design**: Works on desktop, tablet, and mobile

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

Navigate to the `src` directory and run:

```bash
cd src
python app.py
```

The application will start on `http://localhost:5000`

### 3. Access the Application

Open your browser and go to:
```
http://localhost:5000
```

## Usage

1. **Login**: Enter your user ID and password
2. **Choose Recommendation Method**:
   - **Based on Your Activities**: Get personalized recommendations from your watch history
   - **Similar to a Movie**: Search for a movie title to find similar films
3. **Adjust Filters**: Use checkboxes to filter watched movies and ratings
4. **View Results**: Browse through the top 10 recommended movies with match scores

## Project Structure

```
src/
├── app.py                  # Flask application and API routes
├── main.py                 # Original CLI version
├── templates/              # HTML templates
│   ├── login.html         # Login page
│   └── home.html          # Main application page
├── static/                 # Static assets
│   ├── css/
│   │   └── styles.css     # Application styles
│   └── js/
│       └── app.js         # Frontend JavaScript
├── modules/                # Core recommendation logic
│   ├── engine.py
│   ├── find_user_interests.py
│   └── find_by_title.py
└── scripts/                # Utility scripts
    ├── login.py
    ├── register.py
    └── watched_movies.py
```

## API Endpoints

- `POST /api/login` - User authentication
- `POST /api/recommend/by-interests` - Get recommendations based on user interests
- `POST /api/recommend/by-title` - Get recommendations based on movie title

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: SQLite3
- **ML Libraries**: scikit-learn, pandas, numpy
- **Design**: Modern dark theme with gradient effects

## Screenshots

The interface features:
- Clean login page with form validation
- Interactive recommendation options
- Dynamic movie cards with match scores
- User interest tags display
- Smooth animations and transitions

## Notes

- Make sure the database path in `app.py` matches your setup
- The secret key in `app.py` should be changed in production
- Default port is 5000 (can be modified in `app.py`)
