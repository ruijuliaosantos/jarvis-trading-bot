from core.state import JarvisState
from exchange.binance_client import BinanceClient
from logger.logger import log

class JarvisCore:
    def __init__(self):
        self.state = JarvisState.IDLE
        self.exchange = BinanceClient()

    def set_state(self, new_state):
        self.state = new_state
        log.info(f"STATE -> {self.state.value}")

    def health_check(self):
        try:
            self.exchange.ping()
            balance = self.exchange.get_balance()
            log.success(f"Connected to Binance | Balance: {balance} USDT")
            return True
        except Exception as e:
            self.set_state(JarvisState.ERROR)
            log.error(str(e))
            return False

    def scan_market(self, pairs, timeframe):
        self.set_state(JarvisState.SCANNING)
        for pair in pairs:
            log.info(f"Scanning {pair} [{timeframe}]")