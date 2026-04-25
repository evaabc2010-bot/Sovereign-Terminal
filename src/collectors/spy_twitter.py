import httpx
from bs4 import BeautifulSoup
import time

class TwitterGhostRadar:
    def __init__(self):
        # Liste d'instances Nitter publiques (on en met plusieurs au cas où l'une tombe)
        self.instances = ["https://nitter.net", "https://nitter.cz", "https://nitter.privacydev.net"]
        self.headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        # Liste des comptes "Alpha" à surveiller (à compléter)
        self.watchlist = ["aeyakovenko", "solana", "phantom", "JupiterExchange", "solana_daily", "Mert_Mumtaz","rajgokal"]

    def get_latest_tweets(self, username):
        """Récupère les derniers tweets d'un utilisateur sans compte."""
        for instance in self.instances:
            try:
                url = f"{instance}/{username}"
                response = httpx.get(url, headers=self.headers, timeout=15)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'lxml')
                    tweets = []
                    for tweet in soup.find_all("div", class_="tweet-content"):
                        tweets.append(tweet.get_text())
                    return tweets
            except Exception:
                continue
        return []

    def check_reputation(self, project_name):
        """Cherche si on parle du projet en mode 'scam' ou 'gem'."""
        query = project_name.replace("/", " ")
        search_results = []
        for instance in self.instances:
            try:
                search_url = f"{instance}/search?q={query}"
                r = httpx.get(search_url, headers=self.headers, timeout=10)
                if r.status_code == 200:
                    soup = BeautifulSoup(r.text, 'lxml')
                    for t in soup.find_all("div", class_="tweet-content"):
                        search_results.append(t.get_text().lower())
                    break
            except:
                continue
        
        # Analyse rapide de sentiment
        scam_indicators = ['scam', 'fake', 'drainer', 'rug', 'avoid']
        gem_indicators = ['alpha', 'gem', 'huge', 'early', 'build']
        
        scam_score = sum(1 for msg in search_results if any(s in msg for s in scam_indicators))
        gem_score = sum(1 for msg in search_results if any(g in msg for g in gem_indicators))
        
        return {"scam_count": scam_score, "gem_count": gem_score}

# Instance pour l'export
twitter_radar = TwitterGhostRadar()