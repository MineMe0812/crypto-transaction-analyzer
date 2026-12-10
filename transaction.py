class Transaction:
    def __init__(self, transaction_type, coin, amount):
        self.transaction_type = transaction_type
        self.coin = coin
        self.amount = amount

    
    def display(self):
        print(f"{self.transaction_type} {self.coin} {self.amount}")

    
    def get_value(self, price):
        value = self.amount * price
        return value
    
    
    def is_buy(self):
        return self.transaction_type.lower() == 'buy'

    def is_sell(self):
        return self.transaction_type.lower() == 'sell'