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