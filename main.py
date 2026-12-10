import json
import analyzer
import report
from transaction import Transaction
from api_client import get_crypto_prices

def main():
    with open("transactions.json", "r") as file:
        transactions = json.load(file)

    transaction_objects = []
    for transaction_data in transactions:
        transaction_object = Transaction(transaction_data['type'], transaction_data['coin'], transaction_data['amount'])
        transaction_objects.append(transaction_object)

    results, valid_count, invalid_count = analyzer.analyze_transactions(transaction_objects)
    net_results =  analyzer.calculate_net(results)

    coin_id_map = {
        "BTC": "bitcoin",
        "ETH": "ethereum",
        "SOL": "solana",
        "BNB": "binancecoin"
    }
    coin_ids = [
        coin_id_map[coin]
        for coin in results
        if coin in coin_id_map
    ]

    prices = get_crypto_prices(coin_ids)
    if prices is None:
        print("Could not retrieve cryptocurrency prices.")
    else:
        print(prices)
    report.generate_report(results, net_results, valid_count, invalid_count, prices, coin_id_map)

if __name__ == "__main__":
    main()