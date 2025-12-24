from binance.client import Client
from config.config import BINANCE_API_KEY, BINANCE_API_SECRET

def get_client():
    return Client(BINANCE_API_KEY, BINANCE_API_SECRET)

def get_candles(client, symbol, interval, limit):
    klines = client.get_klines(
        symbol=symbol,
        interval=interval,
        limit=limit
    )

    candles = []
    for k in klines:
        candles.append({
            "open": float(k[1]),
            "high": float(k[2]),
            "low": float(k[3]),
            "close": float(k[4]),
        })

    return candles