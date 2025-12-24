def detect_context(swings):
    """
    Classifica o contexto do mercado:
    - range
    - bullish
    - bearish
    """

    if len(swings) < 4:
        return "unknown"

    highs = [s["price"] for s in swings if s["type"] == "HH"]
    lows  = [s["price"] for s in swings if s["type"] == "LL"]

    if len(highs) < 2 or len(lows) < 2:
        return "range"

    if highs[-1] > highs[-2] and lows[-1] > lows[-2]:
        return "bullish"

    if highs[-1] < highs[-2] and lows[-1] < lows[-2]:
        return "bearish"

    return "range"