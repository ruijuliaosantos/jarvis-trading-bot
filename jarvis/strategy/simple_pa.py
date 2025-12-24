def validate_playbook(structure, retest):
    if not structure or not retest:
        return False

    if structure["bias"] == "bullish" and retest["type"] == "HL":
        return True

    if structure["bias"] == "bearish" and retest["type"] == "LH":
        return True

    return False