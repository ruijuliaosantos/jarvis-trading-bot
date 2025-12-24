# structure.py

def detect_structure(swings):
    if not swings or len(swings) < 2:
        return None

    last_high = swings[-1]["high"]
    last_low = swings[-1]["low"]
    prev_high = swings[-2]["high"]
    prev_low = swings[-2]["low"]

    if last_high > prev_high:
        return {
            "bos": "up",
            "last_high": last_high,
            "last_low": prev_low,
            "trend": "bullish"
        }

    if last_low < prev_low:
        return {
            "bos": "down",
            "last_high": prev_high,
            "last_low": last_low,
            "trend": "bearish"
        }

    return None