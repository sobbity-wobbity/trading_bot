import pandas as pd
import metrics

def testDailyReturns():
    close = pd.Series([10.0,20.0,15.0])
    test = metrics.dailyReturns(close)
    assert pd.isna(test.iloc[0])
    assert abs(test.iloc[1]-100)<1e-9
    assert abs(test.iloc[2]+25)<1e-9

def testMovingAvg():
    close = pd.Series([10.0,20.0,15.0])
    test = metrics.movingAvg(close,2)
    assert abs(test.iloc[1]-15.0)<1e-9
    assert abs(test.iloc[2]-17.5)<1e-9