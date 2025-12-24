# market/data.py

from binance_client import client

SYMBOL = "BTCUSDT"
INTERVAL = "1m"
LIMIT = 200


def get_candles():
    klines = client.get_klines(
        symbol=SYMBOL,
        interval=INTERVAL,
        limit=LIMIT
    )

    candles = []

    for k in klines:
        candles.append({
            "open": float(k[1]),
            "high": float(k[2]),
            "low": float(k[3]),
            "close": float(k[4]),
            "volume": float(k[5])
        })

    return candles