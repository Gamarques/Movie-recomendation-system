@echo off
echo 🎬 Sistema de Recomendação de Filmes
echo ====================================

echo ✅ Versões instaladas:
.\env\python.exe -c "import pandas, numpy, sklearn; print(f'Pandas: {pandas.__version__}'); print(f'NumPy: {numpy.__version__}'); print(f'Scikit-learn: {sklearn.__version__}')"

echo.
echo 🔄 Verificando modelo...
if not exist "artifacts\movie_list.pkl" (
    echo ⚠️ Modelo não encontrado. Treinando...
    .\env\python.exe train_model.py
)

echo.
echo 🚀 Iniciando aplicação...
echo 🌐 Acesse: http://localhost:8501
echo.
.\env\python.exe -m streamlit run app_simple.py

pause
