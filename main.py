import matplotlib
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt
import pandas as pd
import requests
from getpass import getpass

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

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

rows = []
for date, values in daily_data.items():
    rows.append({
        "Date": date ,
        "Open": float(values["1. open"]),
        "High": float(values["2. high"]) ,
        "Low": float(values["3. low"]) ,
        "Close": float(values["4. close"]) ,
        "Volume": float(values["5. volume"])
    })

df = pd.DataFrame(rows)
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")
df = df.reset_index(drop=True)
df["Daily_Return"] = df["Close"].pct_change() * 100

print(df[["Date", "Close", "Daily_Return"]].tail(10))
print(df)

plt.figure(figsize=(12,6))

plt.plot(
    df["Date"],
    df["Close"],
    color="blue",
    linewidth=2,
    label="Closing Price"
)

plt.title("IBM Historical Stock Prices")
plt.xlabel("Date")
plt.ylabel("Price (USD)")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.show()

