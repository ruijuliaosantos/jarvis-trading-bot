# core/entry_engine.py

def generate_trade(candles, structure, retest):
    if not structure or not retest:
        return None

    last_close = candles[-1]["close"]
    bias = structure["bias"]
    break_level = structure["break_level"]

    # PLAYBOOK CORE RULE
    if bias == "bullish" and last_close > break_level:
        return {
            "side": "LONG",
            "entry": last_close,
            "structure": structure,
            "retest": retest
        }

    if bias == "bearish" and last_close < break_level:
        return {
            "side": "SHORT",
            "entry": last_close,
            "structure": structure,
            "retest": retest
        }

    return None