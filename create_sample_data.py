import pandas as pd
import numpy as np
import pickle
from pathlib import Path

def create_sample_datasets():
    """Cria datasets de exemplo para quando os arquivos principais não estão disponíveis"""
    
    # Criar diretório
    Path("artifacts").mkdir(exist_ok=True)
    
    # Lista de filmes populares
    sample_movies = pd.DataFrame({
        'movie_id': [550, 551, 27205, 680, 155, 13, 497, 129, 238, 278],
        'title': [
            'Fight Club', 
            'The Matrix', 
            'Inception', 
            'Pulp Fiction', 
            'The Dark Knight', 
            'Forrest Gump', 
            'The Shawshank Redemption',
            'Spirited Away',
            'The Godfather',
            'The Godfather: Part II'
        ]
    })
    
    # Matriz de similaridade com alguns valores realistas
    similarity_matrix = np.array([
        [1.0, 0.3, 0.4, 0.2, 0.5, 0.1, 0.3, 0.1, 0.2, 0.2],
        [0.3, 1.0, 0.6, 0.2, 0.4, 0.1, 0.2, 0.1, 0.2, 0.2],
        [0.4, 0.6, 1.0, 0.3, 0.5, 0.2, 0.3, 0.1, 0.3, 0.3],
        [0.2, 0.2, 0.3, 1.0, 0.3, 0.2, 0.4, 0.1, 0.6, 0.5],
        [0.5, 0.4, 0.5, 0.3, 1.0, 0.2, 0.3, 0.1, 0.4, 0.4],
        [0.1, 0.1, 0.2, 0.2, 0.2, 1.0, 0.3, 0.2, 0.2, 0.2],
        [0.3, 0.2, 0.3, 0.4, 0.3, 0.3, 1.0, 0.2, 0.5, 0.5],
        [0.1, 0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 1.0, 0.1, 0.1],
        [0.2, 0.2, 0.3, 0.6, 0.4, 0.2, 0.5, 0.1, 1.0, 0.8],
        [0.2, 0.2, 0.3, 0.5, 0.4, 0.2, 0.5, 0.1, 0.8, 1.0]
    ])
    
    # Salvar arquivos
    sample_movies.to_pickle('artifacts/sample_movie_list.pkl')
    with open('artifacts/sample_similarity.pkl', 'wb') as f:
        pickle.dump(similarity_matrix, f)
    
    print("✅ Arquivos de exemplo criados com sucesso!")
    print("📁 Arquivos salvos em artifacts/")

if __name__ == "__main__":
    create_sample_datasets()