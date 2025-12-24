def detect_break_and_retest(structure, close):
    """
    structure: dict com highs/lows
    close: preço atual
    """

    highs = [s["price"] for s in structure if s["type"] == "HH"]
    lows  = [s["price"] for s in structure if s["type"] == "LL"]

    if not highs or not lows:
        return None, None

    last_high = max(highs)
    last_low  = min(lows)

    # Break bullish
    if close > last_high:
        return "BULLISH", last_high

    # Break bearish
    if close < last_low:
        return "BEARISH", last_low

    return None, None