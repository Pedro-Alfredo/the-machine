def send_alert(texto, risco, entidades):
    status = "ALTO" if risco > 6 else "BAIXO"
    return {
        "status": status,
        "risco": risco,
        "texto": texto,
        "entidades": entidades
    }