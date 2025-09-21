#!/bin/bash

# Script de inicialização do Movie Recommendation System
# Autor: Gabriel Marques

echo "🎬 Movie Recommendation System - Setup"
echo "======================================"

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"

# Verificar se pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip não encontrado. Por favor, instale pip."
    exit 1
fi

echo "✅ pip encontrado"

# Criar ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
echo "🔄 Ativando ambiente virtual..."
source venv/bin/activate

# Instalar dependências
echo "⬇️ Instalando dependências..."
pip install -r requirements.txt

# Verificar se arquivo .env existe
if [ ! -f ".env" ]; then
    echo "⚠️ Arquivo .env não encontrado. Copiando .env.example..."
    cp .env.example .env
    echo "📝 Por favor, edite o arquivo .env e adicione sua TMDB_API_KEY"
    echo "   Obtenha sua chave em: https://www.themoviedb.org/settings/api"
fi

echo ""
echo "🚀 Setup concluído!"
echo "Para executar a aplicação:"
echo "  1. Configure sua API key no arquivo .env"
echo "  2. Execute: source venv/bin/activate && streamlit run app.py"
echo ""
echo "Ou use Docker:"
echo "  docker-compose up -d"
echo ""
