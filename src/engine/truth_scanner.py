from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

class TruthScanner:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.last_truth = None
        
        # Configuration "Discrète" pour ne pas être bloqué
        options = Options()
        options.add_argument("--headless") # Pas de fenêtre qui s'ouvre
        options.add_argument("--disable-gpu")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    def login(self):
        try:
            self.driver.get("https://truthsocial.com/login")
            time.sleep(3)
            # Remplissage auto (les sélecteurs peuvent varier, à ajuster si besoin)
            self.driver.find_element(By.NAME, "username").send_keys(self.username)
            self.driver.find_element(By.NAME, "password").send_keys(self.password)
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            time.sleep(5)
            print("🏛️ TRUTH SOCIAL : Connexion établie.")
        except Exception as e:
            print(f"⚠️ Erreur Connexion Truth: {e}")

    def scan_trump(self):
        try:
            # On va sur le profil de Trump
            self.driver.get("https://truthsocial.com/@realdonaldtrump")
            time.sleep(4)
            
            # On récupère le texte du dernier "Truth"
            posts = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='status-text']")
            if posts:
                current_truth = posts[0].text
                if current_truth != self.last_truth:
                    self.last_truth = current_truth
                    return current_truth
            return None
        except:
            return None

# Instance pour ton main.py (identifiants à mettre dans ton .env)
truth_bot = TruthScanner("TON_USER", "TON_PASSWORD")