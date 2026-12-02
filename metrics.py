

def dailyReturns(close):
    return close.pct_change()

def movingAvg(close,window):
    return close.rolling(window).mean()