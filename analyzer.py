import csv
from datetime import datetime, timedelta
import statistics

CSV_FILE = "prices_history.csv"

def read_history(player, lookback_days=7):
    """Ritorna lista di (timestamp, price) per il player nelle ultime lookback_days."""
    cutoff = datetime.utcnow() - timedelta(days=lookback_days)
    rows = []
    try:
        with open(CSV_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for r in reader:
                if r["player"] != player:
                    continue
                ts = datetime.fromisoformat(r["timestamp"])
                if ts < cutoff:
                    continue
                try:
                    price = int(r["price"])
                except:
                    continue
                rows.append((ts, price))
    except FileNotFoundError:
        return []

    rows.sort(key=lambda x: x[0])
    return rows


def compute_indicators(player):
    rows = read_history(player, lookback_days=7)
    if not rows:
        return None

    prices = [p for (_, p) in rows]
    current_price = prices[-1]

    last_3 = prices[-3:] if len(prices) >= 3 else prices
    avg3 = round(sum(last_3) / len(last_3), 2)
    avg7 = round(sum(prices) / len(prices), 2)

    stddev = round(statistics.pstdev(prices), 2) if len(prices) >= 2 else 0.0

    pct_vs_avg7 = round((current_price - avg7) / avg7 * 100, 2) if avg7 != 0 else 0.0

    return {
        "current_price": current_price,
        "avg3": avg3,
        "avg7": avg7,
        "stddev": stddev,
        "pct_vs_avg7": pct_vs_avg7,
        "samples": len(prices)
    }


def generate_signal(indicators, profit_threshold=0.10):
    if not indicators:
        return {"signal": "NODATA", "reason": "Nessun dato storico"}

    cp = indicators["current_price"]
    avg7 = indicators["avg7"]

    buy_thresh = 0.03
    sell_thresh = profit_threshold

    if cp < avg7 * (1 - buy_thresh):
        return {
            "signal": "COMPRA",
            "reason": f"Prezzo {cp} è {indicators['pct_vs_avg7']}% vs avg7 ({avg7}) → SOTTOVALUTATO"
        }

    elif cp > avg7 * (1 + sell_thresh):
        return {
            "signal": "VENDI",
            "reason": f"Prezzo {cp} è {indicators['pct_vs_avg7']}% vs avg7 ({avg7}) → OTTIMO PER VENDERE"
        }

    else:
        return {
            "signal": "ATTENDI",
            "reason": f"Prezzo stabile ({indicators['pct_vs_avg7']}% vs avg7)"
        }

