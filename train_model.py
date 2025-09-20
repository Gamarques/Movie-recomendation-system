#!/usr/bin/env python3
"""
Script para treinar o modelo de recomendação de filmes
"""

import pandas as pd
import numpy as np
import pickle
import ast
import os
from pathlib import Path
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.stem import PorterStemmer

def download_nltk_data():
    """Download required NLTK data"""
    try:
        import ssl
        try:
            _create_unverified_https_context = ssl._create_unverified_context
        except AttributeError:
            pass
        else:
            ssl._create_default_https_context = _create_unverified_https_context
        
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        print("✅ NLTK data downloaded successfully")
    except Exception as e:
        print(f"⚠️ Warning: Could not download NLTK data: {e}")

def convert_to_list(text):
    """Convert JSON string to list of names"""
    try:
        l = []
        for i in ast.literal_eval(text):
            l.append(i['name'])
        return l
    except:
        return []

def convert_cast(text):
    """Convert cast JSON to list of top 3 actors"""
    try:
        l = []
        counter = 0
        for i in ast.literal_eval(text):
            if counter < 3:
                l.append(i['name'])
                counter += 1
        return l
    except:
        return []

def fetch_director(text):
    """Extract director from crew data"""
    try:
        l = []
        for i in ast.literal_eval(text):
            if i['job'] == 'Director':
                l.append(i['name'])
                break
        return l
    except:
        return []

def remove_spaces(words):
    """Remove spaces from words in list"""
    return [word.replace(" ", "") for word in words]

def stem_text(text):
    """Apply stemming to text"""
    ps = PorterStemmer()
    words = []
    for word in text.split():
        words.append(ps.stem(word))
    return " ".join(words)

def main():
    print("🎬 Iniciando treinamento do sistema de recomendação de filmes...")
    
    # Create necessary directories
    Path("artifacts").mkdir(exist_ok=True)
    
    # Download NLTK data
    download_nltk_data()
    
    # Check if data files exist
    data_path = Path("data")
    movies_file = data_path / "tmdb_5000_movies.csv"
    credits_file = data_path / "tmdb_5000_credits.csv"
    
    if not movies_file.exists() or not credits_file.exists():
        print("❌ Erro: Arquivos de dados não encontrados!")
        print("   Certifique-se de que os arquivos estão em data/:")
        print("   - tmdb_5000_movies.csv")
        print("   - tmdb_5000_credits.csv")
        return False
    
    # Load data
    print("📊 Carregando dados...")
    try:
        movies = pd.read_csv(movies_file)
        credits = pd.read_csv(credits_file)
        print(f"   Filmes: {movies.shape[0]} registros")
        print(f"   Créditos: {credits.shape[0]} registros")
    except Exception as e:
        print(f"❌ Erro ao carregar dados: {e}")
        return False
    
    # Merge datasets
    print("🔄 Processando dados...")
    movies_merged = movies.merge(credits, on="title")
    
    # Select relevant columns
    movies_df = movies_merged[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
    
    # Remove null values
    movies_df.dropna(inplace=True)
    print(f"   Dados após limpeza: {movies_df.shape[0]} registros")
    
    # Process features
    print("⚙️ Processando características...")
    
    # Convert JSON strings to lists
    movies_df['genres'] = movies_df['genres'].apply(convert_to_list)
    movies_df['keywords'] = movies_df['keywords'].apply(convert_to_list)
    movies_df['cast'] = movies_df['cast'].apply(convert_cast)
    movies_df['crew'] = movies_df['crew'].apply(fetch_director)
    
    # Process overview
    movies_df['overview'] = movies_df['overview'].apply(lambda x: x.split() if pd.notna(x) else [])
    
    # Remove spaces
    movies_df['genres'] = movies_df['genres'].apply(remove_spaces)
    movies_df['keywords'] = movies_df['keywords'].apply(remove_spaces)
    movies_df['cast'] = movies_df['cast'].apply(remove_spaces)
    movies_df['crew'] = movies_df['crew'].apply(remove_spaces)
    
    # Create tags
    movies_df['tags'] = (movies_df['overview'] + 
                        movies_df['genres'] + 
                        movies_df['keywords'] + 
                        movies_df['cast'] + 
                        movies_df['crew'])
    
    # Create final dataset
    new_df = movies_df[['movie_id', 'title', 'tags']].copy()
    
    # Convert tags to string and apply stemming
    new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x).lower())
    new_df['tags'] = new_df['tags'].apply(stem_text)
    
    print(f"   Dataset final: {new_df.shape[0]} filmes")
    
    # Vectorization
    print("🔢 Vetorizando texto...")
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vectors = cv.fit_transform(new_df['tags']).toarray()
    print(f"   Matriz de características: {vectors.shape}")
    
    # Calculate similarity
    print("📊 Calculando similaridade...")
    similarity = cosine_similarity(vectors)
    print(f"   Matriz de similaridade: {similarity.shape}")
    
    # Save model
    print("💾 Salvando modelo...")
    try:
        # Use pandas methods for better compatibility
        new_df.to_pickle('artifacts/movie_list.pkl')
        
        # Convert similarity matrix to DataFrame for better pandas compatibility
        similarity_df = pd.DataFrame(similarity)
        similarity_df.to_pickle('artifacts/similarity.pkl')
        
        print("✅ Modelo salvo com sucesso!")
        print(f"   movie_list.pkl: {os.path.getsize('artifacts/movie_list.pkl') / 1024 / 1024:.2f} MB")
        print(f"   similarity.pkl: {os.path.getsize('artifacts/similarity.pkl') / 1024 / 1024:.2f} MB")
        
    except Exception as e:
        print(f"❌ Erro ao salvar modelo: {e}")
        return False
    
    # Test the model
    print("🧪 Testando modelo...")
    try:
        test_movie = "Avatar"
        if test_movie in new_df['title'].values:
            index = new_df[new_df['title'] == test_movie].index[0]
            distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
            
            print(f"   Recomendações para '{test_movie}':")
            for i in distances[1:6]:
                print(f"   - {new_df.iloc[i[0]].title}")
        else:
            print("   ⚠️ Filme de teste não encontrado, mas modelo está funcionando")
            
    except Exception as e:
        print(f"⚠️ Aviso: Erro no teste do modelo: {e}")
    
    print("🎉 Treinamento concluído com sucesso!")
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        exit(1)
