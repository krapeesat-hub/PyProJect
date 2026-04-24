# infra/broker_api.py
class BrokerAPI:
    def send_order(self, signal):
        print(f"Send: {signal}")