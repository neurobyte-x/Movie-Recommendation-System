// Login functionality
if (document.getElementById('loginForm')) {
    document.getElementById('loginForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const userId = document.getElementById('userId').value;
        const password = document.getElementById('password').value;
        const errorMessage = document.getElementById('errorMessage');
        const loginBtn = document.getElementById('loginBtn');
        const spinner = loginBtn.querySelector('.spinner');
        const btnText = loginBtn.querySelector('span');
        
        // Show loading state
        loginBtn.disabled = true;
        spinner.style.display = 'block';
        btnText.textContent = 'Logging in...';
        errorMessage.style.display = 'none';
        
        try {
            const response = await fetch('/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ user_id: userId, password: password }),
            });
            
            const data = await response.json();
            
            if (data.success) {
                window.location.href = '/home';
            } else {
                errorMessage.textContent = data.message;
                errorMessage.style.display = 'block';
            }
        } catch (error) {
            errorMessage.textContent = 'An error occurred. Please try again.';
            errorMessage.style.display = 'block';
        } finally {
            loginBtn.disabled = false;
            spinner.style.display = 'none';
            btnText.textContent = 'Login';
        }
    });
}

// Home page functionality
function showInterestsForm() {
    hideRecommendationForms();
    document.getElementById('interestsForm').style.display = 'block';
    document.getElementById('interestsCard').style.opacity = '0.5';
    document.getElementById('titleCard').style.opacity = '0.5';
}

function showTitleForm() {
    hideRecommendationForms();
    document.getElementById('titleForm').style.display = 'block';
    document.getElementById('interestsCard').style.opacity = '0.5';
    document.getElementById('titleCard').style.opacity = '0.5';
}

function hideRecommendationForms() {
    document.getElementById('interestsForm').style.display = 'none';
    document.getElementById('titleForm').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
    document.getElementById('interestsCard').style.opacity = '1';
    document.getElementById('titleCard').style.opacity = '1';
}

function hideResults() {
    hideRecommendationForms();
}

function hideError() {
    document.getElementById('errorSection').style.display = 'none';
}

async function getRecommendationsByInterests(event) {
    const filterWatched = document.getElementById('filterWatchedInterests').checked;
    const filterTopRank = document.getElementById('filterTopRankInterests').checked;
    const btn = event.target;
    const spinner = btn.querySelector('.spinner');
    const btnText = btn.querySelector('span');
    
    // Show loading state
    btn.disabled = true;
    spinner.style.display = 'block';
    btnText.textContent = 'Finding recommendations...';
    
    try {
        const response = await fetch('/api/recommend/by-interests', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                filter_watched: filterWatched,
                filter_top_rank: filterTopRank
            }),
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data.recommendations, 'Discover Movies Based on Your Activities', data.user_interests);
        } else {
            showError(data.message);
        }
    } catch (error) {
        showError('An error occurred while fetching recommendations. Please try again.');
    } finally {
        btn.disabled = false;
        spinner.style.display = 'none';
        btnText.textContent = 'Get Recommendations';
    }
}

async function getRecommendationsByTitle(event) {
    const title = document.getElementById('movieTitle').value.trim();
    const filterWatched = document.getElementById('filterWatchedTitle').checked;
    const filterTopRank = document.getElementById('filterTopRankTitle').checked;
    const btn = event.target;
    const spinner = btn.querySelector('.spinner');
    const btnText = btn.querySelector('span');
    
    if (!title) {
        showError('Please enter a movie title.');
        return;
    }
    
    // Show loading state
    btn.disabled = true;
    spinner.style.display = 'block';
    btnText.textContent = 'Finding similar movies...';
    
    try {
        const response = await fetch('/api/recommend/by-title', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                title: title,
                filter_watched: filterWatched,
                filter_top_rank: filterTopRank
            }),
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data.recommendations, `Movies Similar to "${data.search_query}"`, null);
        } else {
            showError(data.message);
        }
    } catch (error) {
        showError('An error occurred while fetching recommendations. Please try again.');
    } finally {
        btn.disabled = false;
        spinner.style.display = 'none';
        btnText.textContent = 'Find Similar Movies';
    }
}

function displayResults(recommendations, title, userInterests) {
    // Hide forms
    document.getElementById('interestsForm').style.display = 'none';
    document.getElementById('titleForm').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
    
    // Show results
    const resultsSection = document.getElementById('resultsSection');
    const resultsTitle = document.getElementById('resultsTitle');
    const movieResults = document.getElementById('movieResults');
    const userInterestsSection = document.getElementById('userInterestsSection');
    
    resultsTitle.textContent = title;
    resultsSection.style.display = 'block';
    
    // Display user interests if available
    if (userInterests) {
        userInterestsSection.style.display = 'block';
        const genresTags = document.getElementById('genresTags');
        const keywordsTags = document.getElementById('keywordsTags');
        
        genresTags.innerHTML = userInterests.genres.map(genre => 
            `<span class="tag genre">🎬 ${genre}</span>`
        ).join('');
        
        keywordsTags.innerHTML = userInterests.keywords.map(keyword => 
            `<span class="tag keyword">🔑 ${keyword}</span>`
        ).join('');
    } else {
        userInterestsSection.style.display = 'none';
    }
    
    // Display movie results
    if (recommendations.length === 0) {
        movieResults.innerHTML = '<p style="text-align: center; color: var(--text-secondary); padding: 40px;">No recommendations found.</p>';
        return;
    }
    
    movieResults.innerHTML = recommendations.map((movie, index) => {
        const similarityPercent = (movie.similarity * 100).toFixed(1);
        return `
            <div class="movie-card">
                <div class="movie-number">${index + 1}</div>
                <div class="movie-title">${escapeHtml(movie.title)}</div>
                <div class="movie-info">
                    ${movie.year ? `<div class="movie-detail">📅 <strong>Year:</strong> ${movie.year}</div>` : ''}
                    ${movie.rating ? `<div class="movie-detail">⭐ <strong>Rating:</strong> ${movie.rating.toFixed(1)}/10</div>` : ''}
                </div>
                ${movie.genres ? `<div class="movie-genres">🎭 ${escapeHtml(movie.genres)}</div>` : ''}
                <div class="similarity-score">
                    <div style="font-size: 0.85rem; color: var(--text-secondary);">Match Score</div>
                    <div style="font-size: 1.1rem; font-weight: bold; color: var(--success-color);">${similarityPercent}%</div>
                    <div class="similarity-bar">
                        <div class="similarity-fill" style="width: ${similarityPercent}%"></div>
                    </div>
                </div>
            </div>
        `;
    }).join('');
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function showError(message) {
    document.getElementById('interestsForm').style.display = 'none';
    document.getElementById('titleForm').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    
    const errorSection = document.getElementById('errorSection');
    const errorText = document.getElementById('errorText');
    
    errorText.textContent = message;
    errorSection.style.display = 'block';
    
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function escapeHtml(text) {
    if (typeof text !== 'string') return text;
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
