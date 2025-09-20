import pandas as pd
import streamlit as st
import requests

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=7036a5d62c096f4eca7581c5dd19db4e&language=en-US".format(movie_id)
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500" + poster_path
            return full_path
        return "https://via.placeholder.com/500x750/cccccc/ffffff?text=No+Poster"
    except:
        return "https://via.placeholder.com/500x750/cccccc/ffffff?text=No+Poster"

def recommend(movie):
    try:
        movie_row = movies[movies['title'] == movie]
        if len(movie_row) == 0:
            st.error("The selected movie was not found.")
            return [], []

        index = movie_row.index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        recommended_movies_name = []
        recommended_movies_poster = []
        for i in distances[1:6]:
            movie_id = movies.iloc[i[0]].movie_id
            recommended_movies_poster.append(fetch_poster(movie_id))
            recommended_movies_name.append(movies.iloc[i[0]].title)
        return recommended_movies_name, recommended_movies_poster
    except Exception as e:
        st.error(f"Error generating recommendations: {str(e)}")
        return [], []

st.header("Movie Recommendation System Using Machine Learning")

try:
    # Usar pd.read_pickle para melhor compatibilidade entre versões
    movies = pd.read_pickle('artifacts/movie_list.pkl')
    similarity_df = pd.read_pickle('artifacts/similarity.pkl')
    # Converter DataFrame back para array numpy
    similarity = similarity_df.values
except Exception as e:
    st.error(f"Error loading model files: {str(e)}")
    st.info("Please run: python train_model_simple.py")
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    'Select a movie or type the title to get a recommendation',
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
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
