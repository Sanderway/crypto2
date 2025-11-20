"""Trend and signal analysis for multiple timeframes."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from .binance_client import Kline
from .indicators import ema, rsi, macd, bollinger_bands, atr, fibonacci_retracements
from .support_resistance import extract_levels


def _series_from_klines(klines: List[Kline]):
    close = [k.close for k in klines]
    high = [k.high for k in klines]
    low = [k.low for k in klines]
    return close, high, low


@dataclass
class TimeframeConfig:
    interval: str
    label: str
    limit: int = 200


@dataclass
class TimeframeAnalysis:
    trend: str
    rsi: float
    macd_hist: float
    bollinger: Dict[str, float]
    supports: List[float]
    resistances: List[float]
    atr: float
    fibs: Dict[str, float]


class TrendAnalyzer:
    def __init__(self, symbol: str):
        self.symbol = symbol

    def analyze(self, klines: List[Kline]) -> TimeframeAnalysis:
        close, high, low = _series_from_klines(klines)

        ma_fast = ema(close, 21)
        ma_slow = ema(close, 55)
        trend = "多头" if ma_fast[-1] > ma_slow[-1] else "空头"

        rsi_val = rsi(close)[-1] or 0.0
        macd_vals = macd(close)
        macd_hist_val = macd_vals["hist"][-1] or 0.0
        bb = bollinger_bands(close)
        atr_val = atr(high, low, close)[-1] or 0.0

        recent_high = max(high[-50:])
        recent_low = min(low[-50:])
        fibs = fibonacci_retracements(recent_high, recent_low)

        levels = extract_levels(klines)

        return TimeframeAnalysis(
            trend=trend,
            rsi=rsi_val,
            macd_hist=macd_hist_val,
            bollinger={
                "upper": bb["upper"][-1] or 0.0,
                "mid": bb["mid"][-1] or 0.0,
                "lower": bb["lower"][-1] or 0.0,
            },
            supports=levels["supports"],
            resistances=levels["resistances"],
            atr=atr_val,
            fibs=fibs,
        )


__all__ = ["TimeframeConfig", "TimeframeAnalysis", "TrendAnalyzer"]
