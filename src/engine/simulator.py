import json
import os
from datetime import datetime

class SovereignSimulator:
    def __init__(self, db_path="vault/paper_trades.json"):
        self.db_path = db_path
        if not os.path.exists("vault"):
            os.makedirs("vault")
        if not os.path.exists(self.db_path):
            with open(self.db_path, "w") as f:
                json.dump([], f)

    def get_sol_price(self):
        # Simulation du prix ou appel API (ici prix fixe pour l'exemple)
        # Idéalement : utiliser une API comme DexScreener ou Jupiter
        return 185.0 

    def simulate_entry(self, project, score):
        """Enregistre une nouvelle position de 20€."""
        price = self.get_sol_price()
        trades = self.load_all_trades()
        
        new_trade = {
            "id": len(trades) + 1,
            "project": project,
            "score": score,
            "entry_price": price,
            "current_price": price,
            "entry_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "OPEN",
            "size_eur": 20.0,
            "pnl_pct": 0.0
        }
        
        trades.append(new_trade)
        self._save_trades(trades)
        return new_trade

    def load_all_trades(self):
        with open(self.db_path, "r") as f:
            return json.load(f)

    def load_open_trades(self):
        return [t for t in self.load_all_trades() if t["status"] == "OPEN"]

    def _save_trades(self, trades):
        with open(self.db_path, "w") as f:
            json.dump(trades, f, indent=4)

    def update_market_prices(self):
        """Met à jour les PnL des positions ouvertes."""
        trades = self.load_all_trades()
        current_price = self.get_sol_price()
        updates = []
        
        for t in trades:
            if t["status"] == "OPEN":
                # Calcul simplifié du PnL
                t["current_price"] = current_price
                t["pnl_pct"] = round(((current_price - t["entry_price"]) / t["entry_price"]) * 100, 2)
                
                # Logique de sortie auto (SL -25% ou TP +100%)
                if t["pnl_pct"] <= -25.0:
                    t["status"] = "CLOSED (SL)"
                    updates.append(f"🔴 SL ATTEINT : {t['project']}")
                elif t["pnl_pct"] >= 100.0:
                    t["status"] = "CLOSED (TP)"
                    updates.append(f"🟢 TP ATTEINT : {t['project']}")
        
        self._save_trades(trades)
        return updates

simulator = SovereignSimulator()