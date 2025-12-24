# market/retest.py

def detect_retest(structure, price, tolerance=0.0015):
    """
    Detecta retest do último BOS
    tolerance = % de tolerância (0.15%)
    """

    if not structure:
        return None

    bos = structure.get("bos")
    last_high = structure.get("last_high")
    last_low = structure.get("last_low")

    if bos == "up" and last_high:
        if abs(price - last_high) / last_high <= tolerance:
            return {
                "type": "bullish_retest",
                "level": last_high
            }

    if bos == "down" and last_low:
        if abs(price - last_low) / last_low <= tolerance:
            return {
                "type": "bearish_retest",
                "level": last_low
            }

    return None