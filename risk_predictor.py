import random

def assess_risk(entidades, texto):
    palavras_chave = ["ataque", "bomba", "tiroteio", "sequestro", "terror", "violência"]
    risco = sum(1 for w in palavras_chave if w in texto.lower())
    risco_final = min(10, risco + random.randint(0, 3))
    return risco_final