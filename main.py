from json import load


def load_currency(file_path: str):
    with open(file_path) as file:
        return load(file)


def converter(cur1: str, cur2: str, val: float):
    data = load_currency("./currency.json")
    if cur1 not in data or cur2 not in data:
        raise Exception("Currency not found in currency.json")
    
    usd_amount = val * data[cur1]
    return usd_amount / data[cur2]


def crypto_converter(coin1: str, coin2: str, val: float):
    crypto_data = load_currency("./crypto.json")
    if coin1 not in crypto_data or coin2 not in crypto_data:
        raise Exception("Crypto not found in crypto.json")
    
    usd_amount = val * crypto_data[coin1]
    return usd_amount / crypto_data[coin2]


# 💵 Пример: гривна → евро
print("UAH → EUR:", converter("uah", "eur", 50))

# ₿ Пример: BTC → ETH
print("BTC → ETH:", crypto_converter("btc", "eth", 0.01))
