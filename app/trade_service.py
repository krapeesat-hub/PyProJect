# app/trade_service.py
from domain.strategy import Strategy
from infra.broker_api import BrokerAPI

class TradeService:
    def __init__(self):
        self.strategy = Strategy()
        self.broker = BrokerAPI()

    def run(self):
        signal = self.strategy.generate_signal()
        self.broker.send_order(signal)