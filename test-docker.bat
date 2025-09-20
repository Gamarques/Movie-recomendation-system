@echo off
echo 🐳 Testando Docker Build...

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker não está rodando. Por favor, inicie o Docker Desktop.
    exit /b 1
)

echo ✅ Docker está rodando

REM Build the image
echo 🔨 Construindo imagem Docker...
docker build -t movie-recommender .

if errorlevel 1 (
    echo ❌ Erro no build da imagem
    exit /b 1
)

echo ✅ Build concluído com sucesso!

echo 🚀 Iniciando container...
docker run -d -p 8503:8501 --name movie-app movie-recommender

if errorlevel 1 (
    echo ❌ Erro ao iniciar container
    exit /b 1
)

echo ✅ Container iniciado com sucesso!
echo 🌐 Aplicação disponível em: http://localhost:8503
echo.
echo Para parar o container:
echo   docker stop movie-app
echo   docker rm movie-app
echo.
pause
