import pickle 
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
    Fetch movie poster from TMDB API with error handling and retry logic
    
    Args:
        movie_id (int): TMDB movie ID
    
    Returns:
        str: URL of the movie poster or default placeholder
    """
    try:
        url = f"{TMDB_BASE_URL}{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        
        # Add timeout and retry logic
        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                
                data = response.json()
                poster_path = data.get('poster_path')
                
                if poster_path:
                    return f"{POSTER_BASE_URL}{poster_path}"
                else:
                    return DEFAULT_POSTER
                    
            except requests.exceptions.RequestException as e:
                if attempt == max_retries - 1:
                    st.warning(f"Erro ao carregar poster: {str(e)}")
                    return DEFAULT_POSTER
                time.sleep(1)  # Wait before retry
                
    except Exception as e:
        st.error(f"Erro inesperado ao buscar poster: {str(e)}")
        return DEFAULT_POSTER

def load_data():
    """
    Load movie data and similarity matrix with error handling
    
    Returns:
        tuple: (movies_df, similarity_matrix) or (None, None) if failed
    """
    try:
        artifacts_path = Path("artifacts")
        movie_list_path = artifacts_path / "movie_list.pkl"
        similarity_path = artifacts_path / "similarity.pkl"
        
        if not movie_list_path.exists() or not similarity_path.exists():
            st.error("❌ Arquivos do modelo não encontrados. Execute o notebook de treinamento primeiro.")
            return None, None
        
        movies = pickle.load(open(movie_list_path, 'rb'))
        similarity = pickle.load(open(similarity_path, 'rb'))
        
        st.success("✅ Modelo carregado com sucesso!")
        return movies, similarity
        
    except Exception as e:
        st.error(f"❌ Erro ao carregar dados: {str(e)}")
        return None, None

def recommend(movie, movies, similarity):
    """
    Recommend movies based on similarity with improved error handling
    
    Args:
        movie (str): Selected movie title
        movies (pd.DataFrame): Movies dataframe
        similarity (np.array): Similarity matrix
    
    Returns:
        tuple: (recommended_names, recommended_posters)
    """
    try:
        # Find movie in dataset
        movie_rows = movies[movies['title'] == movie]
        
        if len(movie_rows) == 0:
            st.error(f"❌ Filme '{movie}' não encontrado no dataset.")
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
                
            except Exception as e:
                st.warning(f"Erro ao processar recomendação: {str(e)}")
                continue
        
        return recommended_movies_name, recommended_movies_poster
        
    except Exception as e:
        st.error(f"❌ Erro ao gerar recomendações: {str(e)}")
        return [], []

def main():
    """Main application function"""
    
    # Page configuration
    st.set_page_config(
        page_title="Sistema de Recomendação de Filmes",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        font-size: 3rem;
        margin-bottom: 2rem;
    }
    .movie-card {
        text-align: center;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .stSelectbox > div > div > select {
        font-size: 1.1rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">🎬 Sistema de Recomendação de Filmes</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ Sobre o Sistema")
        st.write("""
        Este sistema utiliza Machine Learning para recomendar filmes 
        baseado em características como:
        - Gêneros
        - Palavras-chave  
        - Elenco
        - Diretor
        - Sinopse
        """)
        
        st.header("📊 Estatísticas")
        
    # Load data
    with st.spinner("🔄 Carregando modelo..."):
        movies, similarity = load_data()
    
    if movies is None or similarity is None:
        st.stop()
    
    # Update sidebar statistics
    with st.sidebar:
        st.metric("Total de Filmes", len(movies))
        st.metric("Dimensões da Matriz", f"{similarity.shape[0]} x {similarity.shape[1]}")
    
    # Movie selection
    st.subheader("🔍 Selecione um Filme")
    
    movie_list = sorted(movies['title'].values)
    selected_movie = st.selectbox(
        'Digite ou selecione um filme para obter recomendações:',
        movie_list,
        help="Comece a digitar para filtrar os filmes"
    )
    
    # Show selected movie info
    if selected_movie:
        selected_movie_info = movies[movies['title'] == selected_movie].iloc[0]
        
        col1, col2 = st.columns([1, 3])
        with col1:
            poster_url = fetch_poster(selected_movie_info['movie_id'])
            st.image(poster_url, width=200, caption=selected_movie)
        
        with col2:
            st.write(f"**Filme selecionado:** {selected_movie}")
            st.write(f"**ID TMDB:** {selected_movie_info['movie_id']}")
    
    # Recommendation button
    if st.button('🎯 Obter Recomendações', type="primary", use_container_width=True):
        with st.spinner("🔄 Gerando recomendações..."):
            recommended_names, recommended_posters = recommend(selected_movie, movies, similarity)
        
        if recommended_names:
            st.subheader("🎬 Filmes Recomendados")
            st.markdown("---")
            
            # Display recommendations in columns
            cols = st.columns(5)
            
            for idx, (col, name, poster) in enumerate(zip(cols, recommended_names, recommended_posters)):
                with col:
                    st.markdown(f'<div class="movie-card">', unsafe_allow_html=True)
                    st.image(poster, use_column_width=True)
                    st.write(f"**{name}**")
                    
                    # Add rating or additional info if available
                    movie_info = movies[movies['title'] == name]
                    if not movie_info.empty:
                        st.write(f"ID: {movie_info.iloc[0]['movie_id']}")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.warning("⚠️ Não foi possível gerar recomendações para este filme.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; margin-top: 2rem;'>
        <p>🎬 Sistema de Recomendação de Filmes | Powered by Machine Learning</p>
        <p>Dados: TMDB | Algoritmo: Similaridade Coseno</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()