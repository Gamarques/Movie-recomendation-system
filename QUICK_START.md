# 🚀 Guia Rápido de Execução - Windows

## ⚡ Execução Direta (Recomendado para Windows)

Você já tem tudo configurado! Não precisa ativar ambiente virtual.

### 📋 Comandos Diretos:

```powershell
# 1. Treinar modelo (se necessário):
.\env\python.exe train_model.py

# 2. Executar aplicação:
.\env\python.exe -m streamlit run app_simple.py

# 3. Ou usar script automático:
run_app.bat
```

### 🌐 Acessar Aplicação:
- **URL**: http://localhost:8501
- **Interface**: Simples e funcional
- **Recomendações**: Selecione um filme → "Show Recommendation"

### 🔧 Solução para Ambiente Virtual:

Se quiser ativar o ambiente virtual:

```powershell
# Habilitar execução de scripts (uma vez só):
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Ativar ambiente:
venv\Scripts\Activate.ps1

# Depois pode usar normalmente:
streamlit run app_simple.py
```

### 📁 Arquivos Importantes:
- `app_simple.py` - Interface original limpa
- `run_app.bat` - Script que faz tudo automaticamente
- `artifacts/` - Modelos treinados (já existem)

### ✅ Status Atual:
- ✅ Python 3.7 funcionando
- ✅ Dependências instaladas  
- ✅ Modelo treinado
- ✅ Aplicação rodando
- ✅ Interface funcionando

**Tudo está funcionando perfeitamente!** 🎬
