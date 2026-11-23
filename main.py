import requests
from getpass import getpass

api_key = getpass("IWSJPZVMWWV0NAHT")

url = "https://www.alphavantage.co/query"

params = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : "IBM",
    "outputsize" : "compact",
    "apikey": api_key
}

response = requests.get(url, params=params, timeout=20)

print("HTTP:", response.status_code)
print(response.status_code)

data = response.json()

if "Error Message" in data:
    print("API Error:", data["Error Message"])
elif "Note" in data:
    print("API Notice:", data["Note"])
else:
    print("Data received successfully!")
    print(data)

