

def dailyReturns(close):
    return close.pct_change()*100

def movingAvg(close,window):
    return close.rolling(window).mean()