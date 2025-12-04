import requests
from bs4 import BeautifulSoup

# --- Lista dei giocatori da monitorare ---
giocatori = ["Lionel Messi", "Cristiano Ronaldo", "Kylian Mbappé"]

# --- Funzione per ottenere il prezzo di un giocatore ---
def fetch_price(player_name):
    """
    Scarica la pagina web e estrae il prezzo del giocatore.
    Qui puoi mettere l'URL reale e il parsing specifico.
    """
    # Esempio generico: sostituire con URL reale
    url = f"https://www.example.com/players/{player_name.replace(' ', '-')}"
    
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Errore nel recuperare i dati per {player_name}")
        return None
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Qui va il codice specifico per estrarre il prezzo dal sito
    prezzo = None  # sostituire con parsing reale
    
    return prezzo

# --- Test della funzione ---
for g in giocatori:
    prezzo = fetch_price(g)
    print(f"{g}: {prezzo}")
