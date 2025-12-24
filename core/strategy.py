def simple_print_strategy(candles):
    last = candles[-1]
    print(
        f"CLOSE={last['close']} | "
        f"HIGH={last['high']} | "
        f"LOW={last['low']} | "
        f"VOL={last['volume']}"
    )