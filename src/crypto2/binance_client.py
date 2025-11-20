"""Lightweight Binance REST client using only the standard library."""
from __future__ import annotations

import datetime as dt
import json
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import List

BINANCE_BASE_URL = "https://api.binance.com"


@dataclass
class Kline:
    open_time: dt.datetime
    open: float
    high: float
    low: float
    close: float
    volume: float
    close_time: dt.datetime


class BinanceClient:
    """REST-only client for Binance public market data."""

    def fetch_klines(self, symbol: str, interval: str, limit: int = 500) -> List[Kline]:
        params = urllib.parse.urlencode({"symbol": symbol.upper(), "interval": interval, "limit": limit})
        url = f"{BINANCE_BASE_URL}/api/v3/klines?{params}"
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read())
        klines: List[Kline] = []
        for row in data:
            klines.append(
                Kline(
                    open_time=dt.datetime.fromtimestamp(row[0] / 1000, tz=dt.timezone.utc),
                    open=float(row[1]),
                    high=float(row[2]),
                    low=float(row[3]),
                    close=float(row[4]),
                    volume=float(row[5]),
                    close_time=dt.datetime.fromtimestamp(row[6] / 1000, tz=dt.timezone.utc),
                )
            )
        return klines


__all__ = ["BinanceClient", "Kline"]
