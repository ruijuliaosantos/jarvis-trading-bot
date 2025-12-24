def analyze_candles(candles):
    last = candles[-1]
    return {
        "HIGH": last["high"],
        "LOW": last["low"],
        "CLOSE": last["close"],
        "VOL": last["volume"]
    }