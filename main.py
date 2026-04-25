import time
import os
from datetime import datetime
from colorama import Fore, init
from dotenv import load_dotenv

# Importation de tes briques technologiques
from src.collectors.spy_github import get_stealth
from src.engine.truth_scanner import truth_bot
from src.engine.antiscam_pro import advanced_security_check
from src.engine.brain_grok import analyze_alpha
from src.engine.simulator import simulator
from src.engine.macro_news import macro_scanner

# Initialisation
load_dotenv()
init(autoreset=True)

HISTORY = []

def update_history(event):
    global HISTORY
    now = datetime.now().strftime("%H:%M:%S")
    HISTORY.insert(0, f"[{now}] {event}")
    HISTORY = HISTORY[:6]

def draw_dashboard():
    os.system('cls' if os.name == 'nt' else 'clear')
    now = datetime.now().strftime("%H:%M:%S")
    print(Fore.YELLOW + "═"*80)
    print(Fore.WHITE + f"🏛️  SOVEREIGN TERMINAL V16 | " + Fore.GREEN + "LIVE PRODUCTION" + Fore.WHITE + f" | {now}")
    print(Fore.YELLOW + "═"*80)
    print(f"{Fore.CYAN}📡 RADARS : {Fore.WHITE}[GITHUB] [TRUTH] [NEWS-API] [GROK-IA]")
    print(Fore.YELLOW + "─"*80)
    print(Fore.WHITE + "🛰️  DERNIERS SIGNAUX ANALYSÉS :")
    for line in (HISTORY if HISTORY else ["En attente de data..."]):
        print(f"  > {line}")
    print(Fore.YELLOW + "═"*80)

def run_sovereign_engine():
    already_seen = set()
    update_history("Démarrage des systèmes...")
    
    # 1. Connexion Truth Social (Vérifie .env)
    try:
        truth_bot.login()
        update_history("✅ Truth Social : Connecté")
    except:
        update_history("⚠️ Truth Social : Erreur de login")

    while True:
        try:
            draw_dashboard()

            # --- RADAR 1 : NEWS MACRO (NEWS-API) ---
            news_items = macro_scanner.scan_impactful_news()
            for news in news_items:
                # Analyse de sentiment par Grok
                impact = analyze_alpha(news)
                if impact > 80:
                    update_history(f"🌍 BULLISH NEWS: {impact}/100")
                    # On simule un trade si la news est ultra forte sur Solana
                    if "Solana" in news:
                        simulator.simulate_entry("MACRO_PUMP_SOL", impact)

            # --- RADAR 2 : TRUTH SOCIAL (TRUMP) ---
            t_post = truth_bot.scan_trump()
            if t_post:
                t_impact = analyze_alpha(t_post)
                update_history(f"🏛️ TRUTH DETECTED: Impact {t_impact}")
                if t_impact > 85:
                    simulator.simulate_entry("TRUMP_ALPHA", t_impact)

            # --- RADAR 3 : GITHUB STEALTH ---
            projects = get_stealth()
            for p in projects:
                pid = p['full_name']
                if pid not in already_seen:
                    # Sécurité avant tout
                    is_safe, reason = advanced_security_check(p.get('address', ''))
                    
                    if is_safe:
                        grok_score = analyze_alpha(f"Projet: {pid} - {p.get('description', '')}")
                        if grok_score >= 75:
                            update_history(f"🔥 ALPHA GITHUB: {pid} ({grok_score})")
                            simulator.simulate_entry(pid, grok_score)
                    else:
                        update_history(f"🛡️ SCAM ÉVITÉ: {pid[:15]}")
                    
                    already_seen.add(pid)

            # --- MISE À JOUR PORTEFEUILLE ---
            simulator.update_market_prices()
            
            time.sleep(30) # Pause pour éviter le ban des API

        except Exception as e:
            update_history(f"🚨 ERREUR: {str(e)[:40]}")
            time.sleep(10)

if __name__ == "__main__":
    run_sovereign_engine()