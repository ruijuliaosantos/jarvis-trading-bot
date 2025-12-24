# swings.py

def detect_swings(candles):
    """
    Detecta swing highs e swing lows simples
    candles = lista de dicts com open, high, low, close
    """

    if not candles or len(candles) < 3:
        return []

    swings = []

    for i in range(1, len(candles) - 1):
        prev_candle = candles[i - 1]
        curr_candle = candles[i]
        next_candle = candles[i + 1]

        # Swing High
        if (
            curr_candle["high"] > prev_candle["high"]
            and curr_candle["high"] > next_candle["high"]
        ):
            swings.append({
                "type": "high",
                "high": curr_candle["high"],
                "low": curr_candle["low"]
            })

        # Swing Low
        if (
            curr_candle["low"] < prev_candle["low"]
            and curr_candle["low"] < next_candle["low"]
        ):
            swings.append({
                "type": "low",
                "high": curr_candle["high"],
                "low": curr_candle["low"]
            })

    return swings