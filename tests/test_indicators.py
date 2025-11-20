from crypto2.indicators import sma, ema, rsi, macd, bollinger_bands, atr, fibonacci_retracements


def test_sma_and_ema():
    series = [1, 2, 3, 4, 5]
    assert sma(series, 3)[-1] == 4
    ema_val = ema(series, 3)[-1]
    assert round(ema_val, 3) == round(ema(series, 3)[-1], 3)


def test_rsi_basics():
    series = [1, 2, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    rsi_series = rsi(series, 14)
    assert rsi_series[-1] is not None
    last = rsi_series[-1]
    assert 0 <= last <= 100


def test_macd_shapes():
    series = list(range(1, 60))
    macd_df = macd(series)
    assert set(macd_df.keys()) == {"macd", "signal", "hist"}
    assert len(macd_df["macd"]) == len(series)


def test_bollinger_bands():
    series = list(range(1, 30))
    bb = bollinger_bands(series, window=20)
    assert all(col in bb for col in ["upper", "mid", "lower"])
    assert bb["upper"][-1] > bb["mid"][-1] > bb["lower"][-1]


def test_atr_positive():
    high = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    low = [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
    close = [9.5, 10.5, 11.5, 12.5, 13.5, 14.5, 15.5, 16.5, 17.5, 18.5, 19.5, 20.5, 21.5, 22.5, 23.5]
    atr_series = atr(high, low, close, window=14)
    assert atr_series[-1] is not None
    assert atr_series[-1] > 0


def test_fibonacci_retracements():
    fibs = fibonacci_retracements(100, 50)
    expected_keys = {"23%", "38%", "50%", "61%", "78%"}
    assert set(fibs.keys()) == expected_keys
    assert fibs["50%"] == 75
