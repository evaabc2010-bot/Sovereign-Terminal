import os
import subprocess
import shutil

def deep_scan(repo_url, repo_name):
    """Clone le repo et cherche des fonctions de trading réelles."""
    # Création d'un chemin propre pour Windows
    safe_name = repo_name.replace("/", "_").replace("\\", "_")
    vault_path = os.path.join(os.getcwd(), "vault", safe_name)
    
    try:
        # Nettoyage si le dossier existe déjà
        if os.path.exists(vault_path):
            shutil.rmtree(vault_path)
            
        # 1. Tentative de clonage
        # On vérifie si Git est là avant de lancer
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo_url, vault_path], 
            check=True, 
            capture_output=True,
            text=True
        )
        
        # 2. Analyse des fichiers (Recherche d'Alpha technique)
        money_functions = ['swap', 'executeTrade', 'flashloan', 'arbitrage', 'frontrun', 'bundle']
        found_tech = []
        
        for root, dirs, files in os.walk(vault_path):
            for file in files:
                if file.endswith(('.py', '.js', '.sol', '.ts')):
                    file_path = os.path.join(root, file)
                    with open(file_path, 'r', errors='ignore') as f:
                        content = f.read()
                        for func in money_functions:
                            if func in content and func not in found_tech:
                                found_tech.append(func)
        
        return found_tech if found_tech else None

    except FileNotFoundError:
        return ["❌ Erreur : Git n'est pas installé sur ce PC"]
    except Exception as e:
        print(f"🚨 Erreur DeepScan pour {repo_name}: {e}")
        return None