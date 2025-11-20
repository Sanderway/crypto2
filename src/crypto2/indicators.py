"""Indicator calculations implemented with standard library only."""
from __future__ import annotations

import math
from statistics import mean, pstdev
from typing import List, Sequence


def _rolling_stats(values: Sequence[float], window: int):
    avgs: List[float | None] = []
    stds: List[float | None] = []
    for i in range(len(values)):
        if i + 1 < window:
            avgs.append(None)
            stds.append(None)
        else:
            window_slice = values[i + 1 - window : i + 1]
            avgs.append(mean(window_slice))
            stds.append(pstdev(window_slice))
    return avgs, stds


def sma(series: Sequence[float], window: int) -> List[float | None]:
    avgs, _ = _rolling_stats(series, window)
    return avgs


def ema(series: Sequence[float], window: int) -> List[float | None]:
    result: List[float | None] = []
    alpha = 2 / (window + 1)
    prev = None
    for value in series:
        prev = value if prev is None else (value - prev) * alpha + prev
        result.append(prev)
    return result


def rsi(series: Sequence[float], window: int = 14) -> List[float | None]:
    gains: List[float] = [0]
    losses: List[float] = [0]
    for i in range(1, len(series)):
        change = series[i] - series[i - 1]
        gains.append(max(change, 0))
        losses.append(-min(change, 0))

    rsi_values: List[float | None] = []
    for i in range(len(series)):
        if i + 1 < window:
            rsi_values.append(None)
            continue
        avg_gain = mean(gains[i + 1 - window : i + 1])
        avg_loss = mean(losses[i + 1 - window : i + 1])
        if avg_loss == 0:
            rsi_values.append(100.0)
            continue
        rs = avg_gain / avg_loss
        rsi_values.append(100 - (100 / (1 + rs)))
    return rsi_values


def macd(series: Sequence[float], fast: int = 12, slow: int = 26, signal: int = 9):
    ema_fast = ema(series, fast)
    ema_slow = ema(series, slow)
    macd_line: List[float | None] = []
    for fast_val, slow_val in zip(ema_fast, ema_slow):
        if fast_val is None or slow_val is None:
            macd_line.append(None)
        else:
            macd_line.append(fast_val - slow_val)

    signal_line: List[float | None] = []
    prev = None
    alpha = 2 / (signal + 1)
    for val in macd_line:
        if val is None:
            signal_line.append(None)
            continue
        prev = val if prev is None else (val - prev) * alpha + prev
        signal_line.append(prev)

    hist: List[float | None] = []
    for m, s in zip(macd_line, signal_line):
        hist.append(None if m is None or s is None else m - s)

    return {"macd": macd_line, "signal": signal_line, "hist": hist}


def bollinger_bands(series: Sequence[float], window: int = 20, num_std: float = 2.0):
    avgs, stds = _rolling_stats(series, window)
    upper: List[float | None] = []
    lower: List[float | None] = []
    for avg, std in zip(avgs, stds):
        if avg is None or std is None:
            upper.append(None)
            lower.append(None)
        else:
            upper.append(avg + num_std * std)
            lower.append(avg - num_std * std)
    return {"upper": upper, "mid": avgs, "lower": lower}


def atr(high: Sequence[float], low: Sequence[float], close: Sequence[float], window: int = 14) -> List[float | None]:
    trs: List[float] = []
    for i in range(len(high)):
        high_low = high[i] - low[i]
        if i == 0:
            trs.append(high_low)
        else:
            high_close = abs(high[i] - close[i - 1])
            low_close = abs(low[i] - close[i - 1])
            trs.append(max(high_low, high_close, low_close))

    atr_values: List[float | None] = []
    for i in range(len(trs)):
        if i + 1 < window:
            atr_values.append(None)
            continue
        atr_values.append(mean(trs[i + 1 - window : i + 1]))
    return atr_values


def fibonacci_retracements(high: float, low: float) -> dict:
    levels = [0.236, 0.382, 0.5, 0.618, 0.786]
    diff = high - low
    return {f"{int(level*100)}%": high - diff * level for level in levels}


__all__ = [
    "sma",
    "ema",
    "rsi",
    "macd",
    "bollinger_bands",
    "atr",
    "fibonacci_retracements",
]
