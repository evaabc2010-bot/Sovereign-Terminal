import httpx
import os

def analyze_alpha(text):
    api_key = os.getenv("GROK_API_KEY")
    if not api_key: return 50
    
    url = "https://api.x.ai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    payload = {
        "model": "grok-beta",
        "messages": [
            {"role": "system", "content": "Tu es un expert en trading Solana. Analyse le potentiel de pump (0-100). Réponds uniquement par le chiffre."},
            {"role": "user", "content": text}
        ]
    }
    
    try:
        with httpx.Client() as client:
            r = client.post(url, headers=headers, json=payload, timeout=15)
            return int(r.json()['choices'][0]['message']['content'].strip())
    except:
        return 50