from binance.client import Client
from config import API_KEY, API_SECRET

class BinanceClient:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)

    def ping(self):
        self.client.ping()
        return True

    def get_balance(self, asset="USDT"):
        balances = self.client.get_account()["balances"]
        for b in balances:
            if b["asset"] == asset:
                return float(b["free"])
        return 0.0

    def get_klines(self, symbol, interval, limit=200):
        return self.client.get_klines(
            symbol=symbol,
            interval=interval,
            limit=limit
        )