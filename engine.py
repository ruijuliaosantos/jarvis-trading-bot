# engine.py

import time
from market import get_price, get_candles
from jarvis.swings import detect_swings
from structure import detect_structure
from strategy.retest import detect_retest
from state import STATE

ENGINE_RUNNING = False

def engine_loop():
    global ENGINE_RUNNING
    ENGINE_RUNNING = True

    print("[ENGINE] Engine loop started")

    while ENGINE_RUNNING:
        try:
            candles = get_candles()
            price = get_price()

            swings = detect_swings(candles)
            structure = detect_structure(swings)

            STATE["price"] = price
            STATE["structure"] = structure
            STATE["status"] = "RUNNING"
            STATE["last_update"] = time.strftime("%H:%M:%S")

            # RESET
            STATE["retest"] = None
            STATE["signal"] = None

            if structure:
                retest = detect_retest(price, structure)

                if retest == "valid":
                    STATE["retest"] = "valid"
                    STATE["signal"] = "READY"

                    print(f"[ENGINE] RETEST CONFIRMED | Trend: {structure['trend']} | Price: {price}")

        except Exception as e:
            print("[ENGINE ERROR]", e)

        time.sleep(2)