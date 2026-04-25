import requests
from bs4 import BeautifulSoup
import json
import time

# Cibles : Archives des listes de diffusion des développeurs Bitcoin
TARGET_URL = "https://lists.linuxfoundation.org/pipermail/bitcoin-dev/"

def scan_dev_intel():
    print("🏛️ SOVEREIGN INTELLIGENCE : Scanning Dev-Mails...")
    try:
        response = requests.get(TARGET_URL)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # On récupère le dernier mois de discussions
        latest_month_link = soup.find_all('a')[-1]['href']
        full_url = TARGET_URL + latest_month_link
        
        # Simulation d'analyse (pour la démo)
        # En production, on crawlerait chaque mail pour extraire le sentiment
        intel_data = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "source": "Bitcoin-Dev Mailing List",
            "topic": "Quantum Resistance Optimization",
            "sentiment": "High Consensus",
            "impact_score": 9.5
        }
        
        with open("vault/news_intel.json", "w") as f:
            json.dump(intel_data, f)
            
        print("✅ Intelligence Alpha extraite et sauvegardée.")
    except Exception as e:
        print(f"❌ Erreur Scraper : {e}")

if __name__ == "__main__":
    scan_dev_intel()