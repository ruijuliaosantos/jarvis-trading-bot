# structure.py

def detect_structure(swings):
    """
    swings: list of dicts
    example swing:
    {
        "type": "HH" | "HL" | "LH" | "LL",
        "price": float,
        "index": int
    }
    """

    if not swings or len(swings) < 4:
        return None

    last = swings[-1]
    prev = swings[-2]

    structure = {
        "bias": None,
        "break": None,
        "break_level": None,
        "last_swing": last["type"]
    }

    # -------- BULLISH STRUCTURE --------
    if prev["type"] == "HL" and last["type"] == "HH":
        structure["bias"] = "bullish"
        structure["break"] = "BOS"
        structure["break_level"] = last["price"]

    # -------- BEARISH STRUCTURE --------
    elif prev["type"] == "LH" and last["type"] == "LL":
        structure["bias"] = "bearish"
        structure["break"] = "BOS"
        structure["break_level"] = last["price"]

    else:
        return None

    return structure