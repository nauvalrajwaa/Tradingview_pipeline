# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator & strategy backtest pipeline built for Funded account discipline (live execution: `1.Compass v3` + `2.Trigger v6.4` with external sizing & dynamic webhook alerts; backtesting/optimization: `3.Backtest Strat v3.2` `strategy()` with full 10K Essential bars, 3-session annotations, `smt_feed_tf`, `min_sl_pct`, `M15` IRL, realistic default friction, and 18-row diagnostic dashboard), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Trigger v6.4 + `strategy()` Backtest Strat v3.2 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 27 `@preset:` keys; `trigger_position.pine` v6.4 with 53 `@preset:` keys, `sb_scope`, `min_sl_atr`/`min_sl_pct` floors, `max_tp1_rr`/`max_tp2_rr` caps, `M15` IRL, `tCISD/iFVG Saja`, `be_trigger_mode`, `bias_inval_mode`, `sess_exp_scope`, session tags, & Telegram/JSON dynamic alerts; `backtest_lite.pine` v3.2 `strategy()` with 52 `@preset:` keys, realistic default friction, `smt_feed_tf`, 3-session `Asia`/`London`/`NY` shading & labels, broker-synced exits, CSV diagnostic comments, & 18-row `BacktestStats` + diagnostic dashboard)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `02_trigger_xauusd.pine`, `03_backtest_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `02_trigger_nasdaq.pine`, `03_backtest_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (6 bundles, `indicator()` + `strategy()`) & Pine v6 static linter (10 `.pine` files)
- `docs/01..04` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, and R0–R4 Revision Plan

## Run / Test
- Build all 6 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 10 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `03_backtest_*.pine`.
