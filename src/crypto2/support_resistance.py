"""Support and resistance detection using fractal pivot points."""
from __future__ import annotations

from typing import List

from .binance_client import Kline


def extract_levels(klines: List[Kline], lookback: int = 50, tolerance: float = 0.001) -> dict:
    """Return recent support and resistance levels.

    The function scans the last `lookback` candles for pivot highs/lows and
    deduplicates levels that are within a tolerance percentage of each other.
    """
    recent = klines[-lookback:]
    levels: List[float] = []
    for i in range(1, len(recent) - 1):
        prev = recent[i - 1]
        curr = recent[i]
        nxt = recent[i + 1]
        if curr.high > prev.high and curr.high > nxt.high:
            _append_level(levels, curr.high, tolerance)
        if curr.low < prev.low and curr.low < nxt.low:
            _append_level(levels, curr.low, tolerance)

    current_close = recent[-1].close
    supports = sorted([lvl for lvl in levels if lvl <= current_close], reverse=True)
    resistances = sorted([lvl for lvl in levels if lvl > current_close])
    return {"supports": supports, "resistances": resistances}


def _append_level(levels: List[float], price: float, tolerance: float):
    for lvl in levels:
        if abs(price - lvl) / lvl <= tolerance:
            return
    levels.append(price)


__all__ = ["extract_levels"]
