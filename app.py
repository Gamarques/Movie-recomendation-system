import pickle 
import pandas as pd
import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configuração da página
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🍿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #E50914;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .movie-card {
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem;
        background: linear-gradient(145deg, #1e1e1e, #2d2d2d);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
    }
    
    .movie-title {
        font-weight: bold;
        color: #FFFFFF;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #0f0f0f, #1a1a1a);
    }
    
    .stSelectbox label {
        color: #FFFFFF !important;
        font-weight: bold;
    }
    
    .recommendation-container {
        background: rgba(20, 20, 20, 0.8);
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
    }
    
    .info-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def fetch_poster(movie_id):
    api_key = os.getenv('TMDB_API_KEY', '7036a5d62c096f4eca7581c5dd19db4e')
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        else:
            return "https://via.placeholder.com/500x750/333333/FFFFFF?text=No+Image"
    except requests.exceptions.RequestException as e:
        st.error(f"Erro ao buscar poster: {e}")
        return "https://via.placeholder.com/500x750/333333/FFFFFF?text=Error"

def recommend(movie):
    movie_row = movies[movies['title'] == movie]
    if len(movie_row) == 0:
        st.error("🚫 O filme selecionado não foi encontrado.")
        return [], []

    index = movie_row.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movies_name = []
    recommended_movies_poster = []
    
    progress_bar = st.progress(0)
    for i, (idx, score) in enumerate(distances[1:6]):
        movie_id = movies.iloc[idx].movie_id
        recommended_movies_poster.append(fetch_poster(movie_id))
        recommended_movies_name.append(movies.iloc[idx].title)
        progress_bar.progress((i + 1) / 5)
    
    progress_bar.empty()
    return recommended_movies_name, recommended_movies_poster

# Header principal
st.markdown('<h1 class="main-header">🎬 Sistema de Recomendação de Filmes</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #888; font-size: 1.2rem;">Powered by Machine Learning & TMDb API</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 🎯 Como funciona?")
    st.markdown("""
    <div class="info-box">
    <h4>🤖 Algoritmo Inteligente</h4>
    <p>Usamos Machine Learning para analisar padrões e características dos filmes, fornecendo recomendações personalizadas baseadas em similaridade de conteúdo.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📊 Estatísticas")
    movies = pd.read_pickle('artifacts/movie_list.pkl')
    similarity = pd.read_pickle('artifacts/similarity.pkl')
    
    st.metric("Total de Filmes", len(movies))
    st.metric("Matriz de Similaridade", f"{similarity.shape[0]}x{similarity.shape[1]}")
    
    st.markdown("### 🔗 Links Úteis")
    st.markdown("[🎬 TMDb](https://www.themoviedb.org/)")
    st.markdown("[📺 IMDb](https://www.imdb.com/)")

# Conteúdo principal
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("### 🎭 Selecione um filme")
    movie_list = movies['title'].values
    
    selected_movie = st.selectbox(
        'Digite ou selecione um filme para obter recomendações:',
        options=movie_list,
        index=0,
        help="Escolha um filme da lista para receber 5 recomendações similares"
    )
    
    # Botão estilizado
    if st.button('🔍 Mostrar Recomendações', use_container_width=True, type="primary"):
        with st.spinner('🎬 Buscando as melhores recomendações...'):
            recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
            
            if recommended_movie_names:
                st.markdown("### 🎯 Recomendações para você:")
                st.markdown('<div class="recommendation-container">', unsafe_allow_html=True)
                
                # Exibir recomendações em colunas
                cols = st.columns(5)
                for i, (name, poster) in enumerate(zip(recommended_movie_names, recommended_movie_posters)):
                    with cols[i]:
                        st.markdown(f'<div class="movie-card">', unsafe_allow_html=True)
                        st.image(poster, use_container_width=True)
                        st.markdown(f'<div class="movie-title">{name}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Informações adicionais
                st.success(f"✨ Baseado no filme '{selected_movie}', encontramos estas recomendações para você!")

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #666;">Desenvolvido com ❤️ usando Streamlit | Dados fornecidos por TMDb</p>',
    unsafe_allow_html=True
)