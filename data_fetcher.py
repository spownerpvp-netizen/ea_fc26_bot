from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def fetch_price(player_url):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(player_url)

    try:
        wait = WebDriverWait(driver, 10)

        # Selettore corretto del prezzo
        price_element = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".price.inline-with-icon.lowest-price-1")
        ))

        # Prendi solo il numero, rimuovi "," e evita l'immagine
        text = price_element.text.split("\n")[0]
        text = text.replace(",", "")

        price = int(text)

    except Exception as e:
        print("Errore:", e)
        price = None

    driver.quit()
    return price



