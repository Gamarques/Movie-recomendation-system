#!/bin/bash

echo "🎬 Sistema de Recomendação de Filmes"
echo "===================================="

echo "✅ Versões instaladas:"
./env/python -c "import pandas, numpy, sklearn; print(f'Pandas: {pandas.__version__}'); print(f'NumPy: {numpy.__version__}'); print(f'Scikit-learn: {sklearn.__version__}')"

echo ""
echo "🔄 Verificando modelo..."
if [ ! -f "artifacts/movie_list.pkl" ]; then
    echo "⚠️ Modelo não encontrado. Treinando..."
    ./env/python train_model.py
fi

echo ""
echo "🚀 Iniciando aplicação..."
echo "🌐 Acesse: http://localhost:8501"
echo ""
./env/python -m streamlit run app_simple.py
