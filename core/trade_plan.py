def build_trade_plan(structure, retest, risk_R=1.0):
    """
    Retorna trade plan baseado em structure + retest
    """

    if not structure or not retest:
        return None

    bias = structure["bias"]
    break_level = structure["break_level"]
    retest_price = retest["price"]

    if bias == "bullish":
        entry = retest_price
        stop = min(retest_price, break_level)
        risk = entry - stop
        tp = entry + risk * risk_R

    elif bias == "bearish":
        entry = retest_price
        stop = max(retest_price, break_level)
        risk = stop - entry
        tp = entry - risk * risk_R

    else:
        return None

    if risk <= 0:
        return None

    return {
        "bias": bias,
        "entry": round(entry, 2),
        "stop": round(stop, 2),
        "tp": round(tp, 2),
        "R": risk_R
    }