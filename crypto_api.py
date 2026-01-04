import requests

url = "https://api.coinpaprika.com/v1/tickers/btc-bitcoin"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Name:", data["name"])
    print("Symbol:", data["symbol"])
    print("Price (USD):", data["quotes"]["USD"]["price"])
else:
    print("Error fetching data")
