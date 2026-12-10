import requests


def get_crypto_prices(coins: list[str]) -> dict[str, float] | None:
    if not coins:
        print("Coin list cannot be empty!")
        return None
    coin_ids = ",".join(coins)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_ids}&vs_currencies=usd"
    prices = {}
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        for coin in coins:
            coin_data = data.get(coin)
            if coin_data is None:
                print(f"{coin} data is missing!")
                return None

            coin_price = coin_data.get("usd")
            if coin_price is None:
                print(f"{coin} USD price is missing!")
                return None
            elif isinstance(coin_price, bool) or not isinstance(coin_price, (int, float)) or coin_price <= 0:
                print(f"{coin} USD price is wrong!")
                return None

            prices[coin] = coin_price
        
        return prices

    except requests.exceptions.Timeout:
        print("Request timed out!")
        return None

    except requests.exceptions.ConnectionError:
        print("Connection failed!")
        return None

    except requests.exceptions.HTTPError:
        print("HTTP error occurred!")
        return None

    except requests.exceptions.JSONDecodeError:
        print("Invalid JSON response!")
        return None