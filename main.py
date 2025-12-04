# main.py
from data_fetcher import fetch_price
from history_logger import append_price
from analyzer import compute_indicators, generate_signal
from players import players

# Prendiamo il primo giocatore dalla lista
player_name = list(players.keys())[0]
player_url = players[player_name]

print("🔍 Fetching:", player_name)
price = fetch_price(player_url)
print("💰 Prezzo rilevato:", price)

# Salviamo il prezzo nel CSV
append_price(player_name, "ps5", price)
append_price(player_name, "xbox", price)

# Calcoliamo gli indicatori
indicators = compute_indicators(player_name)
print("📊 Indicatori:", indicators)

# Generiamo un segnale
signal = generate_signal(indicators, profit_threshold=0.10)
print("📣 Segnale:", signal)
