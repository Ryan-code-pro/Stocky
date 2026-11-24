import requests
from getpass import getpass

url ="https://www.alphavantage.co/query"
api_key = "IWSJPZVMWWV0NAHT"
params = { 
    "function":  "TIME_SERIES_DAILY",
    "symbol": "IBM",
    "outputsize":"compact",
    "apikey": api_key
}
print("Key length:", len(api_key))
print("Has surrounding whitespace:", api_key != api_key.strip())
response = requests.get(url, params=params, timeout=20)

print("HTTP:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print("Response length:", len(response.text))
print("Raw response", repr(response.text[:500]))

