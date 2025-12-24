# core/paper_trader.py

def simulate_trade(trade, candles):
    side = trade["side"]
    entry = trade["entry"]
    stop = trade["stop"]
    target = trade["target"]

    for c in candles[1:]:
        high = c["high"]
        low = c["low"]

        if side == "LONG":
            if low <= stop:
                return {"result": "LOSS", "exit": stop, "rr": -1}
            if high >= target:
                return {"result": "WIN", "exit": target, "rr": trade["rr"]}

        if side == "SHORT":
            if high >= stop:
                return {"result": "LOSS", "exit": stop, "rr": -1}
            if low <= target:
                return {"result": "WIN", "exit": target, "rr": trade["rr"]}

    return {"result": "OPEN", "exit": None, "rr": None}