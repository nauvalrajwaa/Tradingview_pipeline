# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator pipeline built for Funded account discipline under TradingView Free tier constraints (strictly 2 indicators per chart: `1.Compass v3` + `2.Trigger v6.2 Ultra-Fast`, plus dedicated `3.Backtest Full v2` for M3/M5 full-annotation backtesting without 20s timeout; position sizing managed externally), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Trigger v6.2 / Backtest Full v2 + `strategy()` backtest mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 26 `@preset:` keys; `trigger_position.pine` v6.2 Ultra-Fast with 48 `@preset:` keys, `calc_bars_count=2000`, 4–6 dynamic `request.security()`, `in_warm_win` gating, 5 UDTs, GxT Triad SMT, True BE, Gatekeeper; `backtest_lite.pine` v2 with 47 `@preset:` keys, `calc_bars_count=3000`, Deferred Drawing, 4 annotation modes including Full Packed & Full Classic, sliding window, & 14-row `BacktestStats` dashboard)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `02_trigger_xauusd.pine`, `03_backtest_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `02_trigger_nasdaq.pine`, `03_backtest_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Non-repainting Pine v6 `strategy()` mirror (50% TP1 partial + True BE)
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (6 bundles) & Pine v6 static linter (10 `.pine` files)
- `docs/01..04` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, and R0–R4 Revision Plan

## Run / Test
- Build all 6 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 10 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6).
