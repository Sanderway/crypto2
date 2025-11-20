"""Markdown report assembly for the multi-timeframe analysis."""
from __future__ import annotations

from typing import Dict

from .analysis import TimeframeAnalysis


def format_levels(levels: list[float]) -> str:
    if not levels:
        return "暂无"
    return ", ".join(f"{lvl:,.2f}" for lvl in levels)


def build_markdown_report(symbol: str, tf_data: Dict[str, TimeframeAnalysis]) -> str:
    lines = [f"# {symbol} 多周期分析", ""]
    for label, data in tf_data.items():
        lines.append(f"## {label}")
        lines.append(f"- 趋势：{data.trend}")
        lines.append(f"- RSI：{data.rsi:.2f}")
        lines.append(f"- MACD 柱：{data.macd_hist:.4f}")
        lines.append(
            "- 布林带：上轨 {0:.2f} / 中轨 {1:.2f} / 下轨 {2:.2f}".format(
                data.bollinger["upper"], data.bollinger["mid"], data.bollinger["lower"]
            )
        )
        lines.append(f"- ATR(14)：{data.atr:.2f}")
        lines.append(f"- 近期支撑：{format_levels(data.supports)}")
        lines.append(f"- 近期阻力：{format_levels(data.resistances)}")
        lines.append(
            "- 斐波那契回撤：" + ", ".join(f"{k}: {v:,.2f}" for k, v in data.fibs.items())
        )
        lines.append("")

    # Simple cross-timeframe suggestion
    big_tf = tf_data.get("日线")
    mid_tf = tf_data.get("4小时")
    scalp_tf = tf_data.get("15分钟")

    if big_tf and mid_tf:
        consensus = "同向" if big_tf.trend == mid_tf.trend else "分化"
    else:
        consensus = "未知"

    last_close = None
    if scalp_tf:
        last_close = (
            scalp_tf.supports[0]
            if scalp_tf.supports
            else (scalp_tf.resistances[0] if scalp_tf.resistances else None)
        )

    suggestion_lines = ["## 操作建议"]
    suggestion_lines.append(f"- 日线/4H 趋势共振：{consensus}")
    if last_close and big_tf:
        direction = "多" if big_tf.trend == "多头" else "空"
        stop = last_close - big_tf.atr if direction == "多" else last_close + big_tf.atr
        target = (
            big_tf.resistances[0] if direction == "多" and big_tf.resistances else last_close + 2 * big_tf.atr
        )
        if direction == "空" and big_tf.supports:
            target = big_tf.supports[0]
        suggestion_lines.append(f"- 短线方向：{direction}，参考开仓：{last_close:,.2f}")
        suggestion_lines.append(f"- 止损（基于ATR）：{stop:,.2f}")
        suggestion_lines.append(f"- 第一止盈：{target:,.2f}")
    suggestion_lines.append("- 根据实时波动与指标共振动态调整仓位，避免过度杠杆。")

    lines.extend(["", *suggestion_lines])
    return "\n".join(lines)


__all__ = ["build_markdown_report"]
