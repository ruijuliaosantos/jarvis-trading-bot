def get_candles(client, symbol="BTCUSDT", interval="5m", limit=100):
    klines = client.futures_klines(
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
            "volume": float(k[5])
        })

    return candles