import pandas as pd
import metrics 

cols = ["Date","Open","High","Low","Close"]
df = pd.read_csv(f"data/aapl.csv",usecols=cols,index_col="Date",parse_dates=True)

window = 20

df["daily_ret%"] = metrics.dailyReturns(df["Close"]) 
df[f"SMA{window}"] = metrics.movingAvg(df["Close"],window)

print(df[["daily_ret",f"SMA{window}"]].tail(20))
