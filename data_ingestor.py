import feedparser

def fetch_news(limit=5):
    fontes = [
        "https://feeds.bbci.co.uk/news/rss.xml",
        "https://rss.cnn.com/rss/edition.rss",
        "https://www.rtp.pt/noticias/rss/"
    ]
    artigos = []
    for fonte in fontes:
        feed = feedparser.parse(fonte)
        for entry in feed.entries[:limit]:
            artigos.append(entry.title + " - " + entry.summary)
    return artigos