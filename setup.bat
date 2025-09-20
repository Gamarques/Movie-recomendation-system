@echo off
echo 🎬 Setup do Sistema de Recomendação de Filmes
echo ==============================================

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado. Por favor, instale Python 3.7 ou superior.
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version

REM Criar ambiente virtual
echo 📦 Criando ambiente virtual...
python -m venv venv

REM Ativar ambiente virtual
echo 🔄 Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Atualizar pip
echo ⬆️ Atualizando pip...
python -m pip install --upgrade pip

REM Instalar dependências
echo 📚 Instalando dependências...
pip install -r requirements.txt

REM Verificar se os dados existem
if not exist "data\tmdb_5000_movies.csv" (
    echo ⚠️ Arquivos de dados não encontrados em data\
    echo Por favor, baixe os datasets do TMDB:
    echo - tmdb_5000_movies.csv
    echo - tmdb_5000_credits.csv
    echo E coloque-os na pasta data\
    pause
)

if not exist "data\tmdb_5000_credits.csv" (
    echo ⚠️ Arquivos de dados não encontrados em data\
    echo Por favor, baixe os datasets do TMDB:
    echo - tmdb_5000_movies.csv
    echo - tmdb_5000_credits.csv
    echo E coloque-os na pasta data\
    pause
)

REM Treinar modelo
echo 🤖 Treinando modelo...
python train_model.py

if errorlevel 1 (
    echo ❌ Erro durante o treinamento do modelo
    pause
    exit /b 1
)

echo ✅ Setup concluído com sucesso!
echo.
echo Para executar a aplicação:
echo 1. Ative o ambiente virtual: venv\Scripts\activate.bat
echo 2. Execute: streamlit run app.py
echo.
echo Ou use Docker:
echo    docker-compose up --build
echo.
pause
