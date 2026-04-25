import json
import os
from datetime import datetime

LOG_FILE = "vault/alpha_performance_log.json"

def log_alpha_signal(topic, impact, sentiment):
    # Créer le dossier vault si manquant
    if not os.path.exists("vault"):
        os.makedirs("vault")
        
    # Charger l'historique existant
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            log_data = json.load(f)
    else:
        log_data = []

    # Créer l'entrée
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "topic": topic,
        "impact_score": impact,
        "sentiment": sentiment,
        "verified": False, # Sera passé à True après confirmation du marché
        "price_at_signal": "DATA_PENDING" 
    }

    log_data.append(entry)

    # Sauvegarder
    with open(LOG_FILE, "w") as f:
        json.dump(log_data, f, indent=4)
    print(f"✅ SIGNAL ARCHIVÉ : {topic} (Impact: {impact})")

if __name__ == "__main__":
    # Test rapide
    log_alpha_signal("PQC Lattice Encryption Consensus", 9.6, "High")