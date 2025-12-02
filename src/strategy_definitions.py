import backtrader as bt

class BnHStrategy(bt.Strategy):
    """Buys 95% of cash on the first day and holds."""
    def __init__(self): 
        self.bought = False 
    def next(self):
        if not self.bought:
            self.buy(size=(self.broker.get_cash() * 0.95) / self.datas[0].close[0])
            self.bought = True

class SmaCrossStrategy(bt.Strategy):
    """SMA Crossover (50/200) Strategy"""
    params = (('fast_period', 50), ('slow_period', 200))
    def __init__(self):
        self.sma_fast = bt.indicators.SimpleMovingAverage(self.datas[0].close, period=self.params.fast_period)
        self.sma_slow = bt.indicators.SimpleMovingAverage(self.datas[0].close, period=self.params.slow_period)
        self.crossover = bt.indicators.CrossOver(self.sma_fast, self.sma_slow)
    
    def next(self):
        if self.position:
            if self.crossover < 0: 
                self.close() # Sell Signal
        elif not self.position:
            if self.crossover > 0: 
                self.buy(size=(self.broker.get_cash() * 0.95) / self.datas[0].close[0]) # Buy Signal

class HybridStrategy(bt.Strategy):
    """Hybrid (Price/200) Strategy"""
    params = (('slow_period', 200),)
    def __init__(self):
        self.sma_slow = bt.indicators.SimpleMovingAverage(self.datas[0].close, period=self.params.slow_period)
    
    def next(self):
        if self.position:
            if self.datas[0].close[0] < self.sma_slow: 
                self.close() # Sell Signal
        elif not self.position:
            if self.datas[0].close[0] > self.sma_slow: 
                self.buy(size=(self.broker.get_cash() * 0.95) / self.datas[0].close[0]) # Buy Signal