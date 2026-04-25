import json
import time
import os

def execute_logic():
    print("🏛️ SOVEREIGN EXECUTOR : Monitoring Alpha Signals...")
    
    path = "vault/news_intel.json"
    
    while True:
        if os.path.exists(path):
            with open(path, "r") as f:
                intel = json.load(f)
            
            # CONDITION DE SNIPE : Impact > 9 et Consensus élevé
            if intel['impact_score'] >= 9.0 and intel['sentiment'] == "High Consensus":
                print(f"🚀 [CRITICAL ALPHA] : {intel['topic']} detected!")
                print("⚡ Action: Executing Buy Order via Private RPC...")
                
                # Ici on simulera l'achat en l'ajoutant au PnL du dashboard
                save_trade(intel['topic'])
                
                # On archive pour ne pas re-sniper la même news
                os.remove(path) 
            else:
                print("⏳ Scanning... No high-conviction setup yet.")
        
        time.sleep(10) # Scan toutes les 10 secondes

def save_trade(project_name):
    # Logique pour envoyer le trade dans ton historique de dashboard
    print(f"✅ Position opened on {project_name}. Tracking in Dashboard.")

if __name__ == "__main__":
    execute_logic()