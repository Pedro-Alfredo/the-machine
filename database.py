import sqlite3

def init_db():
    conn = sqlite3.connect("machine.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS alertas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT,
            risco INTEGER,
            status TEXT,
            entidades TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_alert(texto, risco, status, entidades):
    conn = sqlite3.connect("machine.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO alertas (texto, risco, status, entidades) VALUES (?, ?, ?, ?)",
        (texto, risco, status, entidades)
    )
    conn.commit()
    conn.close()

def get_alerts():
    conn = sqlite3.connect("machine.db")
    c = conn.cursor()
    c.execute("SELECT * FROM alertas ORDER BY id DESC LIMIT 20")
    dados = c.fetchall()
    conn.close()
    return dados