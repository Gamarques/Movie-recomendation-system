#!/bin/bash

# Script de setup para o Sistema de Recomendação de Filmes
# Para Windows, execute com Git Bash ou WSL

echo "🎬 Setup do Sistema de Recomendação de Filmes"
echo "=============================================="

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 não encontrado. Por favor, instale Python 3.7 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"

# Criar ambiente virtual
echo "📦 Criando ambiente virtual..."
python3 -m venv venv

# Ativar ambiente virtual
echo "🔄 Ativando ambiente virtual..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Atualizar pip
echo "⬆️ Atualizando pip..."
python -m pip install --upgrade pip

# Instalar dependências
echo "📚 Instalando dependências..."
pip install -r requirements.txt

# Verificar se os dados existem
if [[ ! -f "data/tmdb_5000_movies.csv" || ! -f "data/tmdb_5000_credits.csv" ]]; then
    echo "⚠️ Arquivos de dados não encontrados em data/"
    echo "Por favor, baixe os datasets do TMDB:"
    echo "- tmdb_5000_movies.csv"
    echo "- tmdb_5000_credits.csv"
    echo "E coloque-os na pasta data/"
    read -p "Pressione Enter para continuar quando os arquivos estiverem prontos..."
fi

# Treinar modelo
echo "🤖 Treinando modelo..."
python train_model.py

if [[ $? -eq 0 ]]; then
    echo "✅ Setup concluído com sucesso!"
    echo ""
    echo "Para executar a aplicação:"
    echo "1. Ative o ambiente virtual:"
    if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
        echo "   source venv/Scripts/activate"
    else
        echo "   source venv/bin/activate"
    fi
    echo "2. Execute: streamlit run app.py"
    echo ""
    echo "Ou use Docker:"
    echo "   docker-compose up --build"
else
    echo "❌ Erro durante o treinamento do modelo"
    exit 1
fi
