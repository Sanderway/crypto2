from __future__ import annotations

import argparse
from typing import Dict

from .analysis import TrendAnalyzer, TimeframeConfig
from .binance_client import BinanceClient
from .report import build_markdown_report

TIMEFRAMES = [
    TimeframeConfig(interval="1d", label="日线", limit=200),
    TimeframeConfig(interval="4h", label="4小时", limit=400),
    TimeframeConfig(interval="1h", label="1小时", limit=400),
    TimeframeConfig(interval="15m", label="15分钟", limit=500),
]


def run(symbol: str) -> str:
    client = BinanceClient()
    analyzer = TrendAnalyzer(symbol)

    tf_results: Dict[str, object] = {}
    for tf in TIMEFRAMES:
        klines = client.fetch_klines(symbol, tf.interval, limit=tf.limit)
        tf_results[tf.label] = analyzer.analyze(klines)

    report = build_markdown_report(symbol, tf_results)
    return report


def main():
    parser = argparse.ArgumentParser(description="生成 BTC/ETH 多周期技术分析报告")
    parser.add_argument("symbol", choices=["BTCUSDT", "ETHUSDT"], help="交易对")
    args = parser.parse_args()

    report = run(args.symbol)
    print(report)


if __name__ == "__main__":
    main()
