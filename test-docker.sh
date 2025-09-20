#!/bin/bash

echo "🐳 Testando Docker Build..."

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker não está rodando. Por favor, inicie o Docker Desktop."
    exit 1
fi

echo "✅ Docker está rodando"

# Build the image
echo "🔨 Construindo imagem Docker..."
docker build -t movie-recommender .

if [ $? -eq 0 ]; then
    echo "✅ Build concluído com sucesso!"
    
    echo "🚀 Iniciando container..."
    docker run -d -p 8503:8501 --name movie-app movie-recommender
    
    if [ $? -eq 0 ]; then
        echo "✅ Container iniciado com sucesso!"
        echo "🌐 Aplicação disponível em: http://localhost:8503"
        echo ""
        echo "Para parar o container:"
        echo "  docker stop movie-app"
        echo "  docker rm movie-app"
    else
        echo "❌ Erro ao iniciar container"
    fi
else
    echo "❌ Erro no build da imagem"
    exit 1
fi
