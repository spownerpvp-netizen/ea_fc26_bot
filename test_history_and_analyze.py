# test_history_and_analyze.py

from data_fetcher import fetch_price
from history_logger import append_price
from analyzer import compute_indicators, generate_signal
from players import players

# Usa il primo giocatore definito in players.py
player_name = list(players.keys())[0]
player_url = players[player_name]

print("🔍 Fetching:", player_name)
price = fetch_price(player_url)
print("💰 Prezzo rilevato:", price)

# Salva per entrambe le piattaforme (ps5 e xbox) – stesso valore
append_price(player_name, "ps5", price)
append_price(player_name, "xbox", price)

# Calcolo indicatori statistici
indicators = compute_indicators(player_name)
print("📊 Indicatori:", indicators)

# Genera un segnale (COMPRA, VENDI, ATTENDI)
signal = generate_signal(indicators, profit_threshold=0.10)
print("📣 Segnale:", signal)
