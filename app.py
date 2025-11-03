import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="The Machine", layout="wide")

st.markdown('''
    <style>
    body { background-color: black; color: #00FF00; font-family: monospace; }
    .stButton>button { background-color: #111; color: #0F0; border: 1px solid #0F0; }
    .stDataFrame { color: #0F0; }
    </style>
''', unsafe_allow_html=True)

st.title("THE MACHINE - MODO ATIVO")

if st.button("INICIAR ANÁLISE"):
    st.write("🌀 A Máquina está a processar dados...")
    r = requests.get(f"{API_URL}/scan")
    if r.status_code == 200:
        st.success("📡 Análise concluída. Alertas atualizados.")

alertas = requests.get(f"{API_URL}/alertas").json()["alertas"]
if alertas:
    df = pd.DataFrame(alertas, columns=["ID", "Texto", "Risco", "Status", "Entidades"])
    st.dataframe(df)
else:
    st.warning("⚠️ Nenhum alerta encontrado.")