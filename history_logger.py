import csv
import os
from datetime import datetime

CSV_FILE = "prices_history.csv"
HEADERS = ["timestamp", "player", "platform", "price"]

def append_price(player, platform, price):
    """Aggiunge una riga al CSV con timestamp ISO."""
    row = {
        "timestamp": datetime.utcnow().isoformat(),
        "player": player,
        "platform": platform,
        "price": price
    }

    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
