import validator

def analyze_transactions(transactions):
    totals = {}
    valid_count = 0
    invalid_count = 0
    
    for transaction in transactions:
        is_valid = validator.validate_transaction(transaction)
        if is_valid:
            coin = transaction.coin.upper()
            transaction_type = transaction.transaction_type.lower()
            amount = transaction.amount
            totals.setdefault(coin, {"buy": 0, "sell": 0})
            totals[coin][transaction_type] += amount
            valid_count += 1
        else:
            invalid_count += 1

    return totals, valid_count, invalid_count


def calculate_net(results):
    net_results = {}
    for coin, values in results.items():
        buy = values['buy']
        sell = values['sell']
        net = buy - sell
        net_results[coin] = net
    
    return net_results