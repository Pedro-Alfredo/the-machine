from fastapi import FastAPI
from data_ingestor import fetch_news
from nlp_analyzer import analyze_text
from risk_predictor import assess_risk
from alert_system import send_alert
from database import init_db, save_alert, get_alerts

app = FastAPI(title="The Machine - v2.0")
init_db()

@app.get("/scan")
def scan():
    textos = fetch_news(limit=5)
    alertas = []
    for texto in textos:
        entidades = analyze_text(texto)
        risco = assess_risk(entidades, texto)
        alerta = send_alert(texto, risco, entidades)
        save_alert(texto, risco, alerta["status"], str(alerta["entidades"]))
        alertas.append(alerta)
    return {"alertas": alertas}

@app.get("/alertas")
def listar_alertas():
    return {"alertas": get_alerts()}