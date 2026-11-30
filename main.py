import numpy as np
import matplotlib
matplotlib.use("QtAgg")
from ann import LinearANN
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

if response.status_code == 200:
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

#volatality

df["Volatility_5"] = df["Daily_Return"].rolling(window=5).std()
df["Volatility_10"] = df["Daily_Return"].rolling(window=10).std()

#Volume change

df["Volume_change"] = df["Volume"].pct_change() * 100

#Prepare ANN input and target

X = np.arange(len(df))
y = df["Close"].to_numpy()

print("Input samples: ", len(X))
print("Target samples: ", len(y))

#Import ANN
model = LinearANN()

model.train(
    X,
    y,
    learning_rate=0.01,
    epochs=1000
)

#Generate predictions for historical data
historical_predictions = model.predict(X)

#Generate future day indices
future_X = np.arange(len(df), len(df) + 30)

#Predict future closing prices
future_predictions = model.predict(future_X)

future_dates = pd.bdate_range( start=df["Date"].iloc[-1] + pd.Timedelta(days=1), periods=30)

plt.figure(figsize = (12, 6))

plt.plot(df["Date"], y, label= "Actual Closing Price")

plt.plot(df["Date"], historical_predictions, label="Model Regression Line")

plt.plot(future_dates, future_predictions, label = "Future Predictions", linestyle = "--")

future_dates = pd.bdate_range( start = df["Date"].iloc[-1] + pd.Timedelta(days=1), periods=30)

plt.title("Stocky - IBM Stock Price Prediction")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
