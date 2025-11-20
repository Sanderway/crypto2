# Crypto 多周期分析工具

基于币安 REST API 获取 BTC/ETH 的多周期 K 线数据，使用纯标准库实现经典技术指标，由 Python 负责数值计算与支撑/阻力提取，输出中文 Markdown 报告，可作为调用 GPT 进行定性分析的输入。

## 功能要点
- 周期覆盖：日线、4 小时、1 小时、15 分钟，采用全景分析并强调周期共振。
- 指标：MA/EMA、RSI、MACD、布林带、ATR、斐波那契回撤。
- 支撑阻力：基于分形枢轴点自动提取，避免主观参数。
- 风控：ATR 驱动的止损位建议。
- 输出：中文 Markdown 报告，包含趋势概览、关键位与交易建议。

## 安装
项目仅依赖 Python 标准库，无需额外安装三方依赖。

## 使用
```bash
PYTHONPATH=src python -m crypto2.main BTCUSDT
```
或：
```bash
PYTHONPATH=src python -m crypto2.main ETHUSDT
```

## 目录结构
- `src/crypto2/binance_client.py`：从币安 REST 获取 K 线数据（仅用 urllib）。
- `src/crypto2/indicators.py`：指标计算（SMA/EMA/RSI/MACD/BB/ATR/斐波那契）。
- `src/crypto2/support_resistance.py`：分形支撑/阻力识别。
- `src/crypto2/analysis.py`：多周期趋势判定与指标提取。
- `src/crypto2/report.py`：输出中文 Markdown 报告与操作建议。
- `src/crypto2/main.py`：命令行入口。

## GPT 集成思路
当前代码完成数值计算与报告生成，可直接将指标摘要作为提示词发送给 GPT 进行补充分析；如需调用 GPT，只需将 `build_markdown_report` 的结果作为系统或用户消息传入。
