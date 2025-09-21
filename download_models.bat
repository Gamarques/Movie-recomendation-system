@echo off
REM Script para baixar os modelos necessários - Windows
REM Movie Recommendation System

echo 🎬 Movie Recommendation System - Model Downloader
echo ================================================

REM Criar diretório artifacts se não existir
if not exist "artifacts" mkdir artifacts

echo 📥 Baixando modelos de machine learning...

REM Se os modelos estiverem hospedados em outro lugar
REM Você pode usar PowerShell Invoke-WebRequest ou curl

REM Exemplo:
REM echo ⬇️ Baixando movie_list.pkl...
REM powershell -Command "Invoke-WebRequest -Uri 'LINK_DO_ARQUIVO' -OutFile 'artifacts\movie_list.pkl'"

REM Verificar se os arquivos existem
if exist "artifacts\movie_list.pkl" if exist "artifacts\similarity.pkl" (
    echo ✅ Modelos baixados com sucesso!
) else (
    echo ⚠️ ATENÇÃO: Modelos não encontrados!
    echo    Por favor, baixe manualmente os arquivos:
    echo    - movie_list.pkl
    echo    - similarity.pkl
    echo    E coloque-os na pasta 'artifacts\'
)

echo.
echo 📝 Instruções:
echo 1. Os modelos são necessários para o funcionamento da aplicação
echo 2. Devido ao tamanho (^>100MB), eles não podem ser versionados no GitHub
echo 3. Use Git LFS ou hospede os arquivos externamente
echo.
pause
