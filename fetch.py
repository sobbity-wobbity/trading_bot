import yfinance as yf
import os

def fetch(code,timeperiod="5y"):
    df = yf.Ticker(code).history(period=timeperiod)
    df.index = df.index.tz_localize(None)
    os.makedirs("data",exist_ok=True)
    df.to_csv(f"data/{code}.csv")
    return df

if __name__=="__main__":
    fetch("aapl")