@echo off
REM Script de inicialização do Movie Recommendation System para Windows
REM Autor: Gabriel Marques

echo 🎬 Movie Recommendation System - Setup
echo ======================================

REM Verificar se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python não encontrado. Por favor, instale Python 3.8 ou superior.
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version

REM Verificar se pip está instalado
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip não encontrado. Por favor, instale pip.
    pause
    exit /b 1
)

echo ✅ pip encontrado

REM Criar ambiente virtual se não existir
if not exist "venv" (
    echo 📦 Criando ambiente virtual...
    python -m venv venv
)

REM Ativar ambiente virtual
echo 🔄 Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Instalar dependências
echo ⬇️ Instalando dependências...
pip install -r requirements.txt

REM Verificar se arquivo .env existe
if not exist ".env" (
    echo ⚠️ Arquivo .env não encontrado. Copiando .env.example...
    copy .env.example .env
    echo 📝 Por favor, edite o arquivo .env e adicione sua TMDB_API_KEY
    echo    Obtenha sua chave em: https://www.themoviedb.org/settings/api
)

echo.
echo 🚀 Setup concluído!
echo Para executar a aplicação:
echo   1. Configure sua API key no arquivo .env
echo   2. Execute: venv\Scripts\activate.bat ^&^& streamlit run app.py
echo.
echo Ou use Docker:
echo   docker-compose up -d
echo.
pause
