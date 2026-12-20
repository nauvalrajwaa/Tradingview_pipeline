# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator & strategy backtest pipeline built for Funded account discipline (live execution: `1.Compass v3` + `2.Trigger v6.4` with external sizing & dynamic webhook alerts; backtesting/optimization: `3.Backtest Strat v3.2` `strategy()` with full 10K Essential bars, 3-session annotations, `smt_feed_tf`, `min_sl_pct`, `M15` IRL, realistic default friction, and 18-row diagnostic dashboard), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Trigger v6.4 + `strategy()` Backtest Strat v3.2 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 27 `@preset:` keys; `trigger_position.pine` v6.4 with 54 `@preset:` keys; `backtest_lite.pine` v3.2 `strategy()` with 53 `@preset:` keys; `mtf_backtest.pine` v1.0 **Unified Multi-TF Aligned `strategy()`** with 53 `@preset:` keys, `M15 > M5 > M3` MSS priority, `M15/M5/M3/M1` LTF sweep fallback via gated 1m intrabar bucketing, HTF `WAIT RETEST` auto-upgrade, 22-row diagnostic dashboard with `LTF 1m Sync %`)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `02_trigger_xauusd.pine`, `03_backtest_xauusd.pine`, `04_mtf_backtest_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `02_trigger_nasdaq.pine`, `03_backtest_nasdaq.pine`, `04_mtf_backtest_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (8 bundles, `indicator()` + `strategy()`) & Pine v6 static linter (13 `.pine` files, incl. UDT equality & `request.security_lower_tf` guards)
- `docs/01..04` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, and R0–R4 Revision Plan

## Run / Test
- Build all 8 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 13 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `03_backtest_*.pine`.
