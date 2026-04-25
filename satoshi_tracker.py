import json
import time
import random
import os

def track_satoshi_wallets():
    print("🕵️ SOVEREIGN : Satoshi-Era Wallet Watchdog Active...")
    
    # S'assurer que le dossier vault existe
    if not os.path.exists("vault"):
        os.makedirs("vault")
    
    while True:
        # Simulation d'un scan de la blockchain (Rare et critique)
        alert_detected = random.random() > 0.99  
        
        if alert_detected:
            alert_data = {
                "timestamp": time.strftime("%H:%M:%S"),
                "address_type": "P2PKH (Legacy)",
                "amount": f"{random.randint(50, 1000)} BTC",
                "last_active": "2010-05-14",
                "threat_level": "CRITICAL"
            }
            with open("vault/satoshi_alert.json", "w") as f:
                json.dump(alert_data, f)
            print("🚨 ALERT : Satoshi-era funds moved!")
        
        time.sleep(30)

if __name__ == "__main__":
    track_satoshi_wallets()