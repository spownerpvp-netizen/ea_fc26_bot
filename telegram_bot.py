import json
import time
from analyzer import fetch_price, analizza_prezzo  # ora prende i prezzi da Futbin
from telegram import Bot
import asyncio

# --- Legge la configurazione dal file config.json ---
def load_config():
    with open("config.json", "r", encoding="utf-8") as f:
        return json.load(f)

# --- Funzione asincrona per inviare messaggi Telegram ---
async def send_message(bot, chat_id, message):
    await bot.send_message(chat_id=chat_id, text=message)

# --- Funzione principale del bot ---
async def main():
    config = load_config()
    bot = Bot(token=config["telegram_token"])
    chat_id = config["chat_id"]
    interval = config.get("update_interval_minutes", 15) * 60  # minuti -> secondi

    print(f"Bot avviato. Aggiornamento ogni {interval//60} minuti.")
    
    while True:
        for player in config["watchlist"]:
            prezzo = fetch_price(player)
            segnale, motivo = analizza_prezzo(player, prezzo)
            msg = f"{player}: Prezzo attuale {prezzo} → Segnale: {segnale}\nMotivo: {motivo}"
            await send_message(bot, chat_id, msg)
            print("Inviato:", msg)
        
        print(f"Attendo {interval//60} minuti prima del prossimo aggiornamento...")
        time.sleep(interval)

# --- Avvio del bot ---
if __name__ == "__main__":
    asyncio.run(main())




