#!/bin/bash

# Script para baixar os modelos necessários
# Movie Recommendation System

echo "🎬 Movie Recommendation System - Model Downloader"
echo "================================================"

# Criar diretório artifacts se não existir
mkdir -p artifacts

echo "📥 Baixando modelos de machine learning..."

# Se os modelos estiverem hospedados em outro lugar (ex: Google Drive, Dropbox)
# Você pode adicionar os links aqui

# Exemplo com wget (Linux/Mac):
# echo "⬇️ Baixando movie_list.pkl..."
# wget -O artifacts/movie_list.pkl "LINK_DO_ARQUIVO_MOVIE_LIST"

# echo "⬇️ Baixando similarity.pkl..."
# wget -O artifacts/similarity.pkl "LINK_DO_ARQUIVO_SIMILARITY"

# Verificar se os arquivos existem
if [ -f "artifacts/movie_list.pkl" ] && [ -f "artifacts/similarity.pkl" ]; then
    echo "✅ Modelos baixados com sucesso!"
else
    echo "⚠️ ATENÇÃO: Modelos não encontrados!"
    echo "   Por favor, baixe manualmente os arquivos:"
    echo "   - movie_list.pkl"
    echo "   - similarity.pkl"
    echo "   E coloque-os na pasta 'artifacts/'"
fi

echo ""
echo "📝 Instruções:"
echo "1. Os modelos são necessários para o funcionamento da aplicação"
echo "2. Devido ao tamanho (>100MB), eles não podem ser versionados no GitHub"
echo "3. Use Git LFS ou hospede os arquivos externamente"
echo ""
