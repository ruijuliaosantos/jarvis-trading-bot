import os

SYMBOL = "BTCUSDT"
INTERVAL = "5m"
LIMIT = 200

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")

if not BINANCE_API_KEY or not BINANCE_API_SECRET:
    raise RuntimeError("Chaves da Binance não encontradas nas variáveis de ambiente")