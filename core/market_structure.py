def detect_swings(candles):
    swings = []
    for i in range(2, len(candles) - 2):
        if candles[i]["high"] > candles[i-1]["high"] and candles[i]["high"] > candles[i+1]["high"]:
            swings.append(("H", candles[i]["high"]))
        if candles[i]["low"] < candles[i-1]["low"] and candles[i]["low"] < candles[i+1]["low"]:
            swings.append(("L", candles[i]["low"]))
    return swings

def detect_structure(swings):
    if len(swings) < 4:
        return None

    last = swings[-4:]

    highs = [s for s in last if s[0] == "H"]
    lows = [s for s in last if s[0] == "L"]

    if len(highs) >= 2 and highs[-1][1] > highs[-2][1]:
        return {
            "bias": "bullish",
            "break": "BOS",
            "break_level": highs[-2][1]
        }

    if len(lows) >= 2 and lows[-1][1] < lows[-2][1]:
        return {
            "bias": "bearish",
            "break": "BOS",
            "break_level": lows[-2][1]
        }

    return None