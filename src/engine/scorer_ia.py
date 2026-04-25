def calculate_alpha_score(project_name, stars):
    score = 0
    keywords = ["solana", "alpha", "vault", "trading", "stealth", "bot", "finance", "crypto"]
    
    # Analyse des mots-clés (+15 par mot trouvé)
    for word in keywords:
        if word in project_name.lower():
            score += 15
            
    # Bonus de "Fraîcheur" (Moins de 50 stars = Très récent)
    if stars < 50:
        score += 20
        
    return min(score, 100)

if __name__ == "__main__":
    # Test solo
    print(f"Test score : {calculate_alpha_score('Solana-Bot', 10)}")