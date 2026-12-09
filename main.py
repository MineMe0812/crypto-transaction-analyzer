import json

with open("transactions.json", "r") as file:
    transactions = json.load(file)

def validate_transaction(transaction):
    if not isinstance(transaction, dict):
        return False
    if "type" not in transaction or "coin" not in transaction or "amount" not in transaction:
        return False
    if transaction["type"] not in ["BUY", "SELL"]:
        return False

    if not isinstance(transaction["coin"], str) or not transaction["coin"].strip():
        return False
    
    if isinstance(transaction["amount"], bool) or not isinstance(transaction["amount"], (int, float)) or transaction["amount"] <= 0:
        return False

    return True

def analyze_transactions(transactions):
    totals = {}
    valid_count = 0
    invalid_count = 0
    
    for transaction in transactions:
        is_valid = validate_transaction(transaction)
        if(is_valid):
            coin = transaction['coin'].upper()
            transaction_type = transaction['type'].lower()
            amount = transaction['amount']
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

def generate_report(totals, net_results, valid_count, invalid_count):
    with open("report.txt", "w") as file:
        line = "CRYPTO TRANSACTION REPORT\n"
        file.write(line)
        file.write(f"Valid transactions count: {valid_count}\n")
        file.write(f"Invalid transactions count: {invalid_count}\n")
        line = "=========================\n\n"
        file.write(line)

        for coin, values in totals.items():
            buy = values['buy']
            sell = values['sell']
            net = net_results[coin]
            file.write(f"{coin}\n")
            file.write(f" Total Bought: {buy}\n")
            file.write(f" Total Sold: {sell}\n")
            file.write(f" Net Amount: {net}\n")
            file.write("\n")

results, valid_count, invalid_count = analyze_transactions(transactions)
net_results =  calculate_net(results)

generate_report(results, net_results, valid_count, invalid_count)
