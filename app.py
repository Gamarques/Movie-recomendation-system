import streamlit as st
import pickle
import pandas as pd
import requests
import os
from dotenv import load_dotenv
import urllib.request
import gdown
from pathlib import Path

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
    
    .download-box {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def download_model_files():
    """Download dos arquivos de modelo se não existirem"""
    
    # Criar diretório artifacts se não existir
    Path("artifacts").mkdir(exist_ok=True)
    
    # URLs dos arquivos (você precisará hospedar estes arquivos)
    # Opção 1: Google Drive (exemplo)
    files_to_download = {
        "artifacts/movie_list.pkl": "https://drive.google.com/uc?id=SEU_ID_DO_ARQUIVO_MOVIES",
        "artifacts/similarity.pkl": "https://drive.google.com/uc?id=SEU_ID_DO_ARQUIVO_SIMILARITY"
    }
    
    # Verificar se arquivos existem
    missing_files = []
    for file_path in files_to_download.keys():
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        st.warning("🔄 Baixando arquivos de modelo... Isso pode levar alguns minutos na primeira execução.")
        
        progress_bar = st.progress(0)
        for i, (file_path, url) in enumerate(files_to_download.items()):
            if file_path in missing_files:
                try:
                    st.info(f"📥 Baixando {os.path.basename(file_path)}...")
                    
                    # Se for Google Drive, use gdown
                    if "drive.google.com" in url:
                        gdown.download(url, file_path, quiet=False)
                    else:
                        urllib.request.urlretrieve(url, file_path)
                    
                    progress_bar.progress((i + 1) / len(files_to_download))
                    
                except Exception as e:
                    st.error(f"❌ Erro ao baixar {file_path}: {str(e)}")
                    return False
        
        progress_bar.empty()
        st.success("✅ Arquivos baixados com sucesso!")
        st.rerun()
    
    return True

def load_model_files():
    """Carrega os arquivos de modelo com tratamento de erro"""
    try:
        # Verificar se os arquivos existem
        if not os.path.exists('artifacts/movie_list.pkl') or not os.path.exists('artifacts/similarity.pkl'):
            st.error("📁 Arquivos de modelo não encontrados!")
            
            with st.expander("🔧 Soluções Alternativas", expanded=True):
                st.markdown("""
                ### Opções para resolver:
                
                1. **Clone o repositório completo:**
                   ```bash
                   git clone https://github.com/Gamarques/Movie-recomendation-system.git
                   cd Movie-recomendation-system
                   git lfs pull  # Para baixar arquivos grandes
                   ```
                
                2. **Download manual dos arquivos:**
                   - Baixe os arquivos `movie_list.pkl` e `similarity.pkl`
                   - Coloque na pasta `artifacts/`
                
                3. **Use dados de exemplo:**
                   - Clique no botão abaixo para usar dados limitados
                """)
                
                if st.button("🔄 Usar Dados de Exemplo"):
                    return create_sample_data()
            
            st.stop()
        
        # Carregar arquivos
        movies = pd.read_pickle('artifacts/movie_list.pkl')
        similarity = pd.read_pickle('artifacts/similarity.pkl')
        
        return movies, similarity
        
    except Exception as e:
        st.error(f"❌ Erro ao carregar arquivos: {str(e)}")
        
        if st.button("🔄 Usar Dados de Exemplo"):
            return create_sample_data()
        
        st.stop()

def create_sample_data():
    """Cria dados de exemplo quando os arquivos não estão disponíveis"""
    
    # Lista de filmes populares para demonstração
    sample_movies = pd.DataFrame({
        'movie_id': [550, 551, 552, 553, 554, 555, 556, 557, 558, 559],
        'title': [
            'Fight Club', 'The Matrix', 'Inception', 'Pulp Fiction', 
            'The Dark Knight', 'Forrest Gump', 'The Shawshank Redemption',
            'Goodfellas', 'The Godfather', 'Schindler\'s List'
        ]
    })
    
    # Matriz de similaridade simples (identidade para exemplo)
    import numpy as np
    sample_similarity = np.eye(len(sample_movies))
    
    st.warning("⚠️ Usando dados de exemplo limitados. Para funcionalidade completa, configure os arquivos de modelo.")
    
    return sample_movies, sample_similarity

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

def recommend(movie, movies, similarity):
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

# ==================== MAIN APP ====================

# Header principal
st.markdown('<h1 class="main-header">🎬 Sistema de Recomendação de Filmes</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #888; font-size: 1.2rem;">Powered by Machine Learning & TMDb API</p>', unsafe_allow_html=True)

# Carregar dados
try:
    movies, similarity = load_model_files()
except:
    st.error("❌ Não foi possível carregar os dados. Tente novamente mais tarde.")
    st.stop()

# Sidebar
with st.sidebar:
    st.markdown("### 🎯 Como funciona?")
    st.markdown("""
    <div class="info-box">
    <h4>🤖 Algoritmo Inteligente</h4>
    <p>Usamos Machine Learning para analisar padrões e características dos filmes, fornecendo recomendações personalizadas baseadas em similaridade de conteúdo.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Estatísticas
    st.markdown("### 📊 Estatísticas")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🎬 Filmes", f"{len(movies):,}")
    with col2:
        st.metric("🔗 Conexões", f"{similarity.shape[0] * similarity.shape[1]:,}")
    
    # Informações do sistema
    st.markdown("### ℹ️ Sistema")
    if os.path.exists('artifacts/movie_list.pkl'):
        st.success("✅ Dados completos carregados")
    else:
        st.warning("⚠️ Usando dados de exemplo")
    
    # API Status
    api_key = os.getenv('TMDB_API_KEY')
    if api_key:
        st.success("✅ API TMDb configurada")
    else:
        st.error("❌ API TMDb não configurada")

# Interface principal
st.markdown("### 🎯 Selecione um filme para receber recomendações:")

selected_movie_name = st.selectbox(
    "Digite ou escolha um filme:",
    movies['title'].values,
    index=0,
    help="Escolha um filme da lista para receber 5 recomendações similares"
)

if st.button('🚀 Mostrar Recomendações', type="primary", use_container_width=True):
    with st.spinner('🎬 Analisando preferências e gerando recomendações...'):
        recommended_movies_name, recommended_movies_poster = recommend(selected_movie_name, movies, similarity)
    
    if recommended_movies_name:
        st.markdown('<div class="recommendation-container">', unsafe_allow_html=True)
        st.markdown(f"### 🎯 Filmes recomendados baseados em **{selected_movie_name}**:")
        
        cols = st.columns(5)
        for i, col in enumerate(cols):
            if i < len(recommended_movies_name):
                with col:
                    st.markdown(f'<div class="movie-card">', unsafe_allow_html=True)
                    st.image(recommended_movies_poster[i], use_column_width=True)
                    st.markdown(f'<div class="movie-title">{recommended_movies_name[i]}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Feedback
        st.markdown("---")
        st.markdown("### 💭 Como foram essas recomendações?")
        feedback_cols = st.columns(3)
        with feedback_cols[0]:
            if st.button("👍 Excelentes"):
                st.success("Obrigado pelo feedback!")
        with feedback_cols[1]:
            if st.button("👌 Boas"):
                st.info("Vamos melhorar!")
        with feedback_cols[2]:
            if st.button("👎 Não gostei"):
                st.warning("Feedback recebido!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>🎬 Movie Recommendation System | Powered by Streamlit & TMDb API</p>
    <p>Desenvolvido com ❤️ por Gabriel Marques</p>
</div>
""", unsafe_allow_html=True)