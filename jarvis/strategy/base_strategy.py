class BaseStrategy:
    def evaluate(self, structure, retest, price):
        raise NotImplementedError("Strategy must implement evaluate()")