import httpx
import os
from dotenv import load_dotenv

load_dotenv()

class MacroScanner:
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY")
        self.url = "https://newsapi.org/v2/everything"

    def scan_impactful_news(self):
        """Récupère les news macro qui peuvent faire bouger Solana."""
        params = {
            "q": "Solana OR Bitcoin OR Fed Reserve",
            "sortBy": "publishedAt",
            "language": "en",
            "apiKey": self.api_key,
            "pageSize": 5
        }
        try:
            with httpx.Client() as client:
                r = client.get(self.url, params=params)
                articles = r.json().get("articles", [])
                # On ne garde que le titre et la description
                return [f"{a['title']}: {a['description']}" for a in articles]
        except:
            return []

macro_scanner = MacroScanner()