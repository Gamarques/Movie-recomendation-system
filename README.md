# 🎬 Sistema de Recomendação de Filmes

Um sistema de recomendação de filmes baseado em conteúdo usando Machine Learning e uma interface web interativa com Streamlit.

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Instalação](#instalação)
- [Uso](#uso)
- [Docker](#docker)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Funciona](#como-funciona)
- [API Externa](#api-externa)
- [Contribuição](#contribuição)
- [Licença](#licença)

## 🎯 Sobre o Projeto

Este sistema de recomendação de filmes utiliza técnicas de Machine Learning para sugerir filmes similares baseados em características como:
- Gêneros
- Palavras-chave
- Elenco principal (top 3 atores)
- Diretor
- Sinopse

O sistema processa dados de mais de 5.000 filmes do dataset TMDB (The Movie Database) e utiliza similaridade coseno para encontrar filmes similares.

## ✨ Funcionalidades

- 🔍 **Busca Inteligente**: Selecione um filme e receba 5 recomendações similares
- 🖼️ **Posters dos Filmes**: Visualização dos posters usando a API do TMDB
- 🎨 **Interface Amigável**: Interface web responsiva com Streamlit
- 🚀 **Deploy Fácil**: Containerizado com Docker para deploy simples
- 📊 **Análise de Dados**: Notebook Jupyter com análise exploratória completa

## 🛠️ Tecnologias Utilizadas

### Backend & ML
- **Python 3.7+**
- **Pandas** - Manipulação de dados
- **NumPy** - Computação numérica
- **Scikit-learn** - Algoritmos de ML (TF-IDF, Cosine Similarity)
- **NLTK** - Processamento de linguagem natural (stemming)
- **Pickle** - Serialização do modelo

### Frontend & Interface
- **Streamlit** - Interface web interativa
- **Requests** - Integração com API externa

### Deployment & Containerização
- **Docker** - Containerização
- **Docker Compose** - Orquestração de containers

### Análise de Dados
- **Jupyter Notebook** - Análise exploratória
- **Matplotlib** - Visualização de dados

## 🚀 Instalação

### Opção 1: Instalação Local

1. **Clone o repositório**
```bash
git clone https://github.com/Gamarques/Movie-recomendation-system.git
cd Movie-recomendation-system
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv

# Windows PowerShell:
venv\Scripts\Activate.ps1
# ou se der erro de execução:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1

# Windows Command Prompt:
venv\Scripts\activate.bat

# Linux/Mac:
source venv/bin/activate
```

3. **Instale as dependências (versões compatíveis)**
```bash
pip install pandas==1.1.5 numpy==1.19.5 scikit-learn==0.24.2 streamlit requests nltk matplotlib
```

4. **Execute o treinamento do modelo**
```bash
python train_model.py
```

5. **Execute a aplicação**
```bash
streamlit run app_simple.py
# ou use o script: run_app.bat (Windows) / ./run_app.sh (Linux/Mac)
```

### Opção 2: Docker (Recomendado)

1. **Clone o repositório**
```bash
git clone https://github.com/Gamarques/Movie-recomendation-system.git
cd Movie-recomendation-system
```

2. **Execute com Docker Compose**
```bash
docker-compose up --build
```

**Ou teste com scripts automáticos:**
```bash
# Linux/Mac
chmod +x test-docker.sh
./test-docker.sh

# Windows
test-docker.bat
```

A aplicação estará disponível em `http://localhost:8501` (docker-compose) ou `http://localhost:8503` (script de teste)

## 🎮 Uso

1. **Acesse a aplicação** em `http://localhost:8501`
2. **Selecione um filme** na lista suspensa ou digite o nome
3. **Clique em "Show Recommendation"**
4. **Visualize as 5 recomendações** com posters e títulos

### Exemplo de Uso
```
Filme selecionado: "Titanic"
Recomendações:
1. The Notebook
2. A Walk to Remember
3. Dear John
4. The Vow
5. Me Before You
```

## 🐳 Docker

### Dockerfile
O projeto inclui um Dockerfile otimizado para produção:
- Imagem base Python 3.9-slim
- Instalação otimizada de dependências
- Configuração de usuário não-root
- Exposição da porta 8501

### Docker Compose
O docker-compose.yml facilita o deploy:
- Build automático da imagem
- Mapeamento de portas
- Volume para persistência de dados
- Variáveis de ambiente

### Comandos Docker Úteis
```bash
# Construir e executar
docker-compose up --build

# Executar em background
docker-compose up -d

# Parar containers
docker-compose down

# Ver logs
docker-compose logs -f
```

## 📁 Estrutura do Projeto

```
Movie-recomendation-system/
├── 📊 data/
│   ├── tmdb_5000_movies.csv      # Dataset de filmes
│   └── tmdb_5000_credits.csv     # Dataset de créditos
├── 🎯 artifacts/
│   ├── movie_list.pkl            # Dados processados dos filmes
│   └── similarity.pkl            # Matriz de similaridade
├── 📁 src/
│   └── __init__.py
├── 🔧 env/                       # Ambiente virtual (ignorado no git)
├── 📓 recommender System.ipynb   # Notebook de análise e treinamento
├── 🖥️ app.py                     # Aplicação Streamlit
├── 📋 requirements.txt           # Dependências Python
├── ⚙️ setup.py                   # Configuração do pacote
├── 🐳 Dockerfile                 # Configuração Docker
├── 🐳 docker-compose.yml         # Orquestração Docker
├── 📝 .gitignore                 # Arquivos ignorados pelo Git
└── 📖 README.md                  # Este arquivo
```

## 🧠 Como Funciona

### 1. Preprocessamento dos Dados
```python
# Combina informações relevantes
tags = overview + genres + keywords + cast + crew

# Aplica stemming para normalizar palavras
stemmed_tags = apply_stemming(tags)
```

### 2. Vetorização
```python
# Converte texto em vetores numéricos usando TF-IDF
vectorizer = CountVectorizer(max_features=5000, stop_words='english')
vectors = vectorizer.fit_transform(tags)
```

### 3. Cálculo de Similaridade
```python
# Calcula similaridade coseno entre filmes
similarity_matrix = cosine_similarity(vectors)
```

### 4. Recomendação
```python
# Encontra filmes mais similares
distances = sorted(enumerate(similarity[movie_index]), 
                  key=lambda x: x[1], reverse=True)
recommendations = distances[1:6]  # Top 5
```

## 🌐 API Externa

O sistema utiliza a **TMDB API** para buscar posters dos filmes:

```python
url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=YOUR_API_KEY"
poster_url = f"https://image.tmdb.org/t/p/original{poster_path}"
```

**Nota**: A chave da API está incluída no código para fins de demonstração. Em produção, use variáveis de ambiente.

## 📊 Métricas e Performance

- **Dataset**: 5.000+ filmes do TMDB
- **Dimensionalidade**: 5.000 features (TF-IDF)
- **Algoritmo**: Similaridade Coseno
- **Tempo de Resposta**: < 1 segundo para recomendações
- **Acurácia**: Baseada em feedback dos usuários

## 🔧 Configurações Avançadas

### Variáveis de Ambiente
Crie um arquivo `.env` para configurações:
```env
TMDB_API_KEY=sua_chave_api_aqui
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

### Customização do Modelo
Para ajustar o modelo, modifique no notebook:
- `max_features`: Número máximo de features TF-IDF
- `stop_words`: Lista de stop words
- Número de recomendações retornadas

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Guidelines de Contribuição
- Siga as convenções de código Python (PEP 8)
- Adicione testes para novas funcionalidades
- Atualize a documentação quando necessário
- Use commits descritivos

## 🐛 Problemas Conhecidos

- **API Rate Limit**: A API do TMDB tem limite de requisições
- **Filmes Não Encontrados**: Alguns filmes podem não ter poster disponível
- **Performance**: Carregamento inicial pode ser lento devido ao tamanho dos arquivos pickle

## 🔧 Troubleshooting

### Problemas com Ambiente Virtual no Windows

**Erro: `activate` não é reconhecido**
```powershell
# Solução 1: Use o caminho completo
venv\Scripts\Activate.ps1

# Solução 2: Se der erro de política de execução
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1

# Solução 3: Use Command Prompt ao invés do PowerShell
cmd
venv\Scripts\activate.bat
```

**Erro: `conda activate env` não funciona**
```powershell
# O projeto não usa conda, use o ambiente virtual Python padrão:
venv\Scripts\Activate.ps1
# ou execute diretamente sem ativar:
.\env\python.exe -m streamlit run app_simple.py
```

### Problemas com Pandas/Pickle

**Erro: `No module named 'pandas.core.indexes.numeric'`**

Este erro ocorre devido à incompatibilidade entre versões do pandas usadas para criar e carregar arquivos pickle. Soluções:

1. **Usar pd.read_pickle() em vez de pickle.load()**:
   ```python
   # Em vez de:
   import pickle
   with open('arquivo.pkl', 'rb') as f:
       dados = pickle.load(f)
   
   # Use:
   import pandas as pd
   dados = pd.read_pickle('arquivo.pkl')
   ```

2. **Instalar versão específica compatível**:
   ```bash
   pip install pandas==1.3.5 numpy==1.19.5 scikit-learn==0.24.2
   ```

3. **Executar o script train_model_simple.py** que gera arquivos compatíveis:
   ```bash
   python train_model_simple.py
   ```

### Execução Rápida (sem ativar ambiente)

Se tiver problemas com ambiente virtual:
```powershell
# Windows - execute diretamente do ambiente existente:
.\env\python.exe train_model.py
.\env\python.exe -m streamlit run app_simple.py

# Ou use os scripts prontos:
run_app.bat
```

## 🚀 Próximas Funcionalidades

- [ ] Sistema de avaliação de usuários
- [ ] Recomendações baseadas em avaliações
- [ ] Cache de posters para melhor performance
- [ ] API REST para integração externa
- [ ] Sistema de autenticação de usuários
- [ ] Análise de sentimento em reviews

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

**Gabriel Marques** - [@Gamarques](https://github.com/Gamarques)
- Email: gabrielgamarques1@gmail.com
- LinkedIn: [Gabriel Marques](https://linkedin.com/in/gabrielgamarques)

## 🙏 Agradecimentos

- [TMDB](https://www.themoviedb.org/) pelos dados de filmes
- [Streamlit](https://streamlit.io/) pela excelente framework de web apps
- Comunidade Python e Machine Learning

---

⭐ **Se este projeto foi útil para você, considere dar uma estrela no repositório!**