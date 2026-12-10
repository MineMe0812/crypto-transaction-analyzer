import json
import analyzer
import report
from transaction import Transaction

def main():
    with open("transactions.json", "r") as file:
        transactions = json.load(file)

    transaction_objects = []
    for transaction_data in transactions:
        transaction_object = Transaction(transaction_data['type'], transaction_data['coin'], transaction_data['amount'])
        transaction_objects.append(transaction_object)

    results, valid_count, invalid_count = analyzer.analyze_transactions(transaction_objects)
    net_results =  analyzer.calculate_net(results)

    report.generate_report(results, net_results, valid_count, invalid_count)

if __name__ == "__main__":
    main()