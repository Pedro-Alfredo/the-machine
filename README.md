# 🧠 The Machine (Inspirada em Person of Interest)

A Máquina analisa notícias reais, identifica pessoas e eventos e calcula o risco de cada situação.

## Instalação
pip install -r requirements.txt
python -m spacy download en_core_web_sm

## Execução
1. Iniciar API: uvicorn main:app --reload
2. Iniciar interface: streamlit run ui/app.py

Acesse http://localhost:8501
