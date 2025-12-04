from data_fetcher import fetch_price
from players import players

for name, url in players.items():
    print("🔍 Leggo prezzo di:", name)
    price = fetch_price(url)
    print("💰 Prezzo:", price)
    print("---------------")
