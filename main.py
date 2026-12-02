import pandas as pd

cols = ["Date","Open","High","Low","Close"]
df = pd.read_csv(f"data/aapl.csv",usecols=cols,index_col="Date",parse_dates=True)

window = 10
df["SMA_10"] = df[["Close"]].rolling(window = window).mean()
print(df[["Close","SMA_10"]].tail(20))