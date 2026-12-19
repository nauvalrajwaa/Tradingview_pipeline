# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator pipeline built for Funded account discipline under TradingView Free tier constraints (strictly 2 indicators per chart: `1.Compass v3` + `2.Trigger v6.0`; position sizing managed externally), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` v3/v6.0 + `strategy()` backtest mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 26 `@preset:` keys; `trigger_position.pine` v6.0 with 48 `@preset:` keys, 5 UDTs, GxT Triad SMT, True BE, integrated Gatekeeper)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `02_trigger_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `02_trigger_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Non-repainting Pine v6 `strategy()` mirror (50% TP1 partial + True BE)
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder & Pine v6 static linter
- `docs/01..04` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, and R0–R4 Revision Plan

## Run / Test
- Build pair bundles: `python3 scripts/build_pairs.py`
- Lint all 7 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6).
