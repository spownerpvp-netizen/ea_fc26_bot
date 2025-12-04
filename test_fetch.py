from data_fetcher import fetch_price

giocatori = ["Lionel Messi", "Cristiano Ronaldo", "Kylian Mbappé"]

for g in giocatori:
    prezzo = fetch_price(g)
    print(f"{g}: {prezzo}")
