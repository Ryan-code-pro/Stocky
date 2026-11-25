import requests
from getpass import getpass

api_key = "IWSJPZVMWWV0NAHT"

url = "https://www.alphavantage.co/query"

params = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : "IBM",
    "outputsize" : "compact",
    "apikey": api_key
}

response = requests.get(url, params=params, timeout=20)

data = response.json()

print("HTTP:", response.status_code)
print(response.status_code)

daily_data = data["Time Series (Daily)"]

for date, values in daily_data.items():
    closing_price = float(values["4. close"])
    print("the closing price on ", date, "was", closing_price)


