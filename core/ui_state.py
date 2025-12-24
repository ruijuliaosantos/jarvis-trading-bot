# core/ui_state.py

def build_ui_state(symbol, interval, structure, retest, signal, price, running=True):
    status = "WAITING"

    if structure and retest:
        status = "READY"

    if signal:
        status = "SIGNAL"

    return {
        "status": status,
        "running": running,
        "symbol": symbol,
        "interval": interval,
        "price": round(price, 2) if price else None,
        "structure": structure,
        "retest": retest,
        "signal": signal
    }