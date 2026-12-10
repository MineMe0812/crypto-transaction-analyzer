from transaction import Transaction

def validate_transaction(transaction):
    if not isinstance(transaction, Transaction):
        return False
    transaction_type = transaction.transaction_type.upper()
    if transaction_type not in ["BUY", "SELL"]:
        return False

    if not isinstance(transaction.coin, str) or not transaction.coin.strip():
        return False
    
    if isinstance(transaction.amount, bool) or not isinstance(transaction.amount, (int, float)) or transaction.amount <= 0:
        return False

    return True