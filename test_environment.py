#!/usr/bin/env python3
"""
Script de teste para verificar se o ambiente está funcionando
"""

print("🧪 Testando ambiente Python...")

try:
    import pandas as pd
    print(f"✅ Pandas {pd.__version__} - OK")
except Exception as e:
    print(f"❌ Pandas - ERRO: {e}")

try:
    import numpy as np
    print(f"✅ NumPy {np.__version__} - OK")
except Exception as e:
    print(f"❌ NumPy - ERRO: {e}")

try:
    import sklearn
    print(f"✅ Scikit-learn {sklearn.__version__} - OK")
except Exception as e:
    print(f"❌ Scikit-learn - ERRO: {e}")

try:
    import streamlit as st
    print(f"✅ Streamlit - OK")
except Exception as e:
    print(f"❌ Streamlit - ERRO: {e}")

try:
    import pickle
    print("✅ Pickle - OK")
except Exception as e:
    print(f"❌ Pickle - ERRO: {e}")

# Teste específico para o problema do pandas.core.indexes.numeric
try:
    # Criar um DataFrame simples
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    
    # Salvar usando pickle
    with open('test_pickle.pkl', 'wb') as f:
        pickle.dump(df, f)
    
    # Carregar usando pickle
    with open('test_pickle.pkl', 'rb') as f:
        df_loaded = pickle.load(f)
    
    print("✅ Pickle com DataFrames - OK")
    
    # Limpar arquivo de teste
    import os
    os.remove('test_pickle.pkl')
    
except Exception as e:
    print(f"❌ Pickle com DataFrames - ERRO: {e}")

print("\n🎉 Teste concluído!")
