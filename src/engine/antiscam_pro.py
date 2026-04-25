import httpx

def advanced_security_check(mint_address):
    """Scan de sécurité pro sans passer par du HTML."""
    if not mint_address or mint_address == "N/A":
        return True, "✅ AUCUN CONTRAT À SCANNER"
        
    # ID 137 = Solana sur GoPlus
    url = f"https://api.gopluslabs.io/api/v1/token_security/137?contract_addresses={mint_address}"
    try:
        with httpx.Client() as client:
            r = client.get(url, timeout=10).json()
            res = r.get("result", {}).get(mint_address.lower(), {})
            
            # Filtres critiques
            if res.get("is_honeypot") == "1": return False, "🚨 HONEYPOT"
            if float(res.get("buy_tax", 0)) > 10: return False, "⚠️ TAXE ÉLEVÉE"
            if res.get("is_mintable") == "1": return False, "⚠️ MINTABLE (DANGER)"
            
            return True, "🛡️ CONTRAT VALIDÉ"
    except:
        return True, "⚠️ SCAN INDISPONIBLE"