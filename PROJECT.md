# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator & strategy backtest pipeline built for Funded account discipline (live execution: `01_compass` v3 + `indicators/01_trigger_single` v6.5 + `indicators/02_trigger_mtf` v1.0 with dynamic webhook alerts, `tCISD/iFVG` entry buffer, & SSMT Quarter Box ribbon; backtesting/optimization: `strategies/01_backtest_single` v3.3 + `strategies/02_backtest_mtf` v1.1 `strategy()` with full 10K Essential bars, 3-session annotations, `smt_feed_tf`, `min_sl_pct`, realistic default friction, and 18/22-row diagnostic dashboards), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Trigger v6.4 + `strategy()` Backtest Strat v3.2 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 27 `@preset:` keys; `trigger_position.pine` v6.5 with 56 `@preset:` keys; `mtf_trigger.pine` v1.0 **Unified MTF Live `indicator()`** with 56 `@preset:` keys, zero sizing; `backtest_lite.pine` v3.3 `strategy()` with 55 `@preset:` keys; `mtf_backtest.pine` v1.1 **Unified Multi-TF `strategy()`** with 55 `@preset:` keys, `M15 > M5 > M3` MSS priority, `M15/M5/M3/M1` LTF sweep fallback via gated 1m intrabar bucketing, HTF `WAIT RETEST` auto-upgrade, 22-row diagnostic dashboard with `LTF 1m Sync %`; all 4 LTF cores include `grp_buf` + `grp_qbox`)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `indicators/01_trigger_single_xauusd.pine`, `indicators/02_trigger_mtf_xauusd.pine`, `strategies/01_backtest_single_xauusd.pine`, `strategies/02_backtest_mtf_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `indicators/01_trigger_single_nasdaq.pine`, `indicators/02_trigger_mtf_nasdaq.pine`, `strategies/01_backtest_single_nasdaq.pine`, `strategies/02_backtest_mtf_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (10 bundles: Compass + 2 indicators + 2 strategies per pair) & Pine v6 static linter (16 `.pine` files, incl. UDT equality, CE10137/CE10271, `request.security_lower_tf`, and zero `strategy.*` indicator guard)
- `docs/01..04` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, and R0–R4 Revision Plan

## Run / Test
- Build all 10 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 16 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py scripts/analyze_backtest.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `strategies/*.pine`.
