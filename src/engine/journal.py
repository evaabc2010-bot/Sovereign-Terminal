import json
from datetime import datetime

LOG_FILE = "daily_activity.json"

def log_activity(project_name, score, status="Scan"):
    """Enregistre chaque action du bot pour le rapport du soir."""
    entry = {
        "time": datetime.now().strftime("%H:%M"),
        "project": project_name,
        "score": score,
        "status": status
    }
    
    try:
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []
        
    data.append(entry)
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_daily_summary():
    """Prépare le texte du rapport final."""
    try:
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
        
        if not data: return "Rien à signaler aujourd'hui. Le radar est resté calme."
        
        pepites = [p for p in data if p['score'] >= 70]
        summary = f"🏛️ *RAPPORT QUOTIDIEN : NEURONAL SOVEREIGN*\n"
        summary += f"━━━━━━━━━━━━━━━━━━━━\n"
        summary += f"📡 *Activité :* {len(data)} projets analysés.\n"
        summary += f"💎 *Pépites détectées :* {len(pepites)}\n\n"
        
        for p in pepites[-5:]: # On affiche les 5 dernières
            summary += f"• `{p['project']}` (Score: {p['score']})\n"
            
        # On vide le fichier pour le lendemain
        with open(LOG_FILE, "w") as f: json.dump([], f)
        
        return summary
    except:
        return "Erreur lors de la génération du rapport."