import pandas as pd
import streamlit as st
import requests
import os
import time
from pathlib import Path

# Configuration
TMDB_API_KEY = "7036a5d62c096f4eca7581c5dd19db4e"
TMDB_BASE_URL = "https://api.themoviedb.org/3/movie/"
POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"
DEFAULT_POSTER = "https://via.placeholder.com/500x750/cccccc/ffffff?text=No+Poster"

def fetch_poster(movie_id):
    """
    Fetch movie poster from TMDB API with error handling
    """
    try:
        url = f"{TMDB_BASE_URL}{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        
        # Add timeout and retry logic
        max_retries = 2
        for attempt in range(max_retries):
            try:
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                
                data = response.json()
                poster_path = data.get('poster_path')
                
                if poster_path:
                    return f"{POSTER_BASE_URL}{poster_path}"
                else:
                    return DEFAULT_POSTER
                    
            except requests.exceptions.RequestException:
                if attempt == max_retries - 1:
                    return DEFAULT_POSTER
                time.sleep(0.5)  # Wait before retry
                
    except Exception:
        return DEFAULT_POSTER

def load_data():
    """
    Load movie data and similarity matrix with better error handling
    """
    try:
        artifacts_path = Path("artifacts")
        movie_list_path = artifacts_path / "movie_list.pkl"
        similarity_path = artifacts_path / "similarity.pkl"
        
        if not movie_list_path.exists() or not similarity_path.exists():
            st.error("❌ Model files not found. Please run the training notebook first.")
            st.info("Run: `python train_model.py` to generate the model files.")
            return None, None
        
        # Load with error handling for different pandas versions
        try:
            movies = pd.read_pickle(movie_list_path)
            similarity_df = pd.read_pickle(similarity_path)
            # Convert back to numpy array for compatibility with existing code
            similarity = similarity_df.values
            return movies, similarity
        except Exception as e:
            st.error(f"❌ Error loading model files: {str(e)}")
            st.info("The model files might be corrupted. Please retrain the model.")
            return None, None
        
    except Exception as e:
        st.error(f"❌ Unexpected error: {str(e)}")
        return None, None

def recommend(movie, movies, similarity):
    """
    Get movie recommendations
    """
    try:
        # Find movie in dataset
        movie_rows = movies[movies['title'] == movie]
        
        if len(movie_rows) == 0:
            st.error(f"Movie '{movie}' not found in dataset.")
            return [], []

        index = movie_rows.index[0]
        
        # Calculate similarities and get top recommendations
        distances = sorted(
            list(enumerate(similarity[index])), 
            reverse=True, 
            key=lambda x: x[1]
        )
        
        recommended_movies_name = []
        recommended_movies_poster = []
        
        # Get top 5 recommendations (excluding the movie itself)
        for i in distances[1:6]:
            try:
                movie_id = movies.iloc[i[0]].movie_id
                movie_title = movies.iloc[i[0]].title
                
                poster_url = fetch_poster(movie_id)
                
                recommended_movies_name.append(movie_title)
                recommended_movies_poster.append(poster_url)
                
            except Exception:
                continue
        
        return recommended_movies_name, recommended_movies_poster
        
    except Exception as e:
        st.error(f"❌ Error generating recommendations: {str(e)}")
        return [], []

# Main application
st.header("🎬 Movie Recommendation System Using Machine Learning")

# Load data
movies, similarity = load_data()

if movies is None or similarity is None:
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    'Select a movie or type the title to get a recommendation',
    movie_list
)

if st.button('Show Recommendation'):
    with st.spinner('Generating recommendations...'):
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie, movies, similarity)
    
    if recommended_movie_names:
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.text(recommended_movie_names[0])
            st.image(recommended_movie_posters[0])
        with col2:
            st.text(recommended_movie_names[1])
            st.image(recommended_movie_posters[1])
        with col3:
            st.text(recommended_movie_names[2])
            st.image(recommended_movie_posters[2])
        with col4:
            st.text(recommended_movie_names[3])
            st.image(recommended_movie_posters[3])
        with col5:
            st.text(recommended_movie_names[4])
            st.image(recommended_movie_posters[4])
    else:
        st.warning("⚠️ Could not generate recommendations for this movie.")