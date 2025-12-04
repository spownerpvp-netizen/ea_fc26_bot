import asyncio
import json
from analyzer import analyze_prices  # la tua funzione che ritorna segnali
from telegram import Bot

# -----------------------------
# Carica configurazione
# -----------------------------
with open("config.json") as f:
    config = json.load(f)

TOKEN = config["telegram_token"]
CHAT_ID = config.get("chat_id")  # puoi aggiungere il tuo chat_id se vuoi
watchlist = config["watchlist"]

bot = Bot(token=TOKEN)

# -----------------------------
# Funzione principale asincrona
# -----------------------------
async def main():
    # analizza i giocatori
    segnali = analyze_prices(watchlist)
    
    for s in segnali:
        nome = s["giocatore"]
        prezzo = s["prezzo"]
        segnale = s["segnale"]
        msg = f"{nome}: Prezzo attuale {prezzo} → Segnale: {segnale}"
        await bot.send_message(chat_id=CHAT_ID, text=msg)
        print("Inviato:", msg)

# -----------------------------
# Avvia il bot
# -----------------------------
if __name__ == "__main__":
    asyncio.run(main())
