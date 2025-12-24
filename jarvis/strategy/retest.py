def detect_retest(price, structure, tolerance=0.002):
    if not structure:
        return None

    bos = structure["bos"]
    level = structure["last_high"] if bos == "up" else structure["last_low"]

    zone_low = level * (1 - tolerance)
    zone_high = level * (1 + tolerance)

    if zone_low <= price <= zone_high:
        return "valid"

    return None