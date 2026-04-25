import os

class SovereignOracle:
    def __init__(self):
        # Dictionnaire des stratégies détectables
        self.strategies = {
            "Arbitrage DEX": ["jupiter", "raydium", "meteora", "price_diff", "arbitrage"],
            "MEV Sniper": ["mempool", "jito", "bundle", "tip", "frontrun"],
            "Liquidity Tracker": ["pool_created", "add_liquidity", "monitor_logs"],
            "Copy Trading": ["follow_wallet", "mirror_trade", "whale_watch"],
            "IA Agent Trading": ["eliza", "ai_agent", "openai", "inference", "prediction"]
        }

    def analyze_vault_project(self, project_name):
        """Lit les fichiers du projet dans le vault et devine l'utilité."""
        safe_name = project_name.replace("/", "_")
        vault_path = os.path.join(os.getcwd(), "vault", safe_name)
        
        if not os.path.exists(vault_path):
            return "Dossier introuvable (Échec du clonage Git ?)"

        detected_strategies = []
        file_count = 0

        # On parcourt les fichiers de code
        for root, dirs, files in os.walk(vault_path):
            for file in files:
                if file.endswith(('.py', '.js', '.ts', '.sol', '.rs')):
                    file_count += 1
                    try:
                        with open(os.path.join(root, file), 'r', errors='ignore') as f:
                            content = f.read().lower()
                            for strategy, keywords in self.strategies.items():
                                if any(key in content for key in keywords):
                                    if strategy not in detected_strategies:
                                        detected_strategies.append(strategy)
                    except:
                        continue

        if not detected_strategies:
            return "Analyse indéterminée (Code obscur ou protégé)."
        
        return " | ".join(detected_strategies)

# Instance globale
oracle = SovereignOracle()