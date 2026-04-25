import httpx
import base64

def check_for_scam(repo_full_name):
    """Analyse les fichiers sensibles pour détecter des tentatives de vol de clés."""
    # Mots-clés qui sentent mauvais
    red_flags = [
        'private_key', 'mnemonic', 'secret_key', 'seed_phrase', 
        'discord.com/api/webhooks', 'telegram.org/bot', 'eval(', 'exec('
    ]
    
    # On regarde le fichier principal (souvent index.js, bot.py, main.py)
    # Pour l'exemple, on vérifie si le repo contient des mots-clés dans sa description/README
    url = f"https://api.github.com/repos/{repo_full_name}/readme"
    
    try:
        r = httpx.get(url, timeout=5)
        if r.status_code == 200:
            content = base64.b64decode(r.json()['content']).decode('utf-8').lower()
            found_flags = [f for f in red_flags if f in content]
            
            if found_flags:
                return f"⚠️ SUSPECT ({', '.join(found_flags)})"
            return "✅ SAFE (README)"
        return "❓ INCONNU"
    except:
        return "❓ ERREUR SCAN"