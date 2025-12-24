import requests
from config.settings import SYMBOL

def get_price():
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={SYMBOL}"
    r = requests.get(url, timeout=5)
    return float(r.json()["price"])