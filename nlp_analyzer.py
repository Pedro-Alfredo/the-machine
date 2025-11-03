import spacy
nlp = spacy.load("en_core_web_sm")

def analyze_text(texto):
    doc = nlp(texto)
    entidades = [(ent.text, ent.label_) for ent in doc.ents]
    return entidades