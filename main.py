import matplotlib
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt
import pandas as pd
import requests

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

if response.status_code == "200":
    print("API data fetched successfully")

if "Time Series (Daily)" not in data:
    raise ValueError(f"API response error: {data}")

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

#Feature engineering

df["MA_5"] = df["Close"].rolling(window=5).mean()
df["MA_10"] = df["Close"].rolling(window=10).mean()
df["MA_20"] = df["Close"].rolling(window=20).mean()

df["Target"] = df["Daily_Return"].shift(-1)

print("feature engineering complete")
#volatality

df["Volatility_5"] = df["Daily_Return"].rolling(window=5).std()
df["Volatility_10"] = df["Daily_Return"].rolling(window=10).std()

#Volume change

df["Volume_change"] = df["Volume"].pct_change() * 100

#preparign data

features = [ "Daily_Return", "MA_5", "MA_10", "MA_20", "Volatility_5", "Volatility_10", "Volume_change"]
target = "Target"
model_data = df[features + [target]].copy() #removes info not needed
model_data = model_data.dropna() #removes empty rows

print("Usable model data: ",len(model_data))

print("Data preparation complete")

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


#train test split

X = model_data[features]
Y = model_data[target]

split-index = int(len(model_data) * 0.8) 
X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("training set samples: ", len(X_train))
print("test set samples: ", len(X_test))

