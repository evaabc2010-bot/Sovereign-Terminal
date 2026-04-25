import httpx
import time

def get_stealth():
    """Scanne GitHub par catégories pour éviter les erreurs 422 et les timeouts."""
    
    # Groupes optimisés pour ne pas dépasser les limites de l'API
    categories = {
        "MEV & Trading": ['mev-bot-solana', 'arbitrage-bot-dex', 'sandwich-bot'],
        "Lancements": ['pump-fun-bundler', 'solana-sniper-bot', 'stealth-launch-tool'],
        "IA Agents": ['solana-ai-agent', 'eliza-plugin-solana', 'ai-trading-intelligence'],
        "Alpha Infra": ['alpha-vault-stealth', 'copy-trading-solana']
    }
    
    all_items = []
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "NeuronalSovereign-V3"
    }

    print("🛰️  Scan des secteurs en cours...")

    for name, keywords in categories.items():
        query = " OR ".join(keywords)
        url = f"https://api.github.com/search/repositories?q={query}&sort=updated&order=desc"
        
        try:
            # On utilise un timeout plus long pour éviter le 'getaddrinfo failed'
            with httpx.Client(timeout=20.0, follow_redirects=True) as client:
                response = client.get(url, headers=headers)
                
                if response.status_code == 200:
                    items = response.json().get('items', [])
                    print(f"✅ {name} : {len(items)} projets trouvés.")
                    all_items.extend(items)
                elif response.status_code == 403:
                    print(f"⏳ Limite GitHub atteinte. Pause de 60s...")
                    time.sleep(60)
                elif response.status_code == 422:
                    print(f"⚠️ Erreur 422 sur {name} (Requête trop complexe).")
                else:
                    print(f"❌ Erreur {response.status_code} sur {name}")

            # Petite pause entre chaque catégorie pour laisser respirer la connexion
            time.sleep(2)

        except httpx.ConnectError:
            print(f"🌐 Erreur Réseau sur {name} : Vérifie ta connexion ou ton DNS.")
            time.sleep(5)
        except Exception as e:
            print(f"🚨 Erreur inattendue sur {name} : {e}")
            
    return all_items