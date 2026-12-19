# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT (Inner Circle Trader) TradingView Pine Script v6 indicator pipeline built for Funded account discipline under TradingView Free tier constraints (strictly 2 indicators per chart: `1.Compass` + `2.Trigger`), replicated and calibrated across 2 instruments: **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`/`NQ`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()`, planned `strategy()` mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Planned Python build/lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Canonical Single Source of Truth (`compass_map.pine` v2, `trigger_position.pine` v5.3)
- `pairs/xauusd/` — Gold ready-to-paste indicators (`01_compass_xauusd.pine`, `02_trigger_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste indicators (`01_compass_nasdaq.pine`, `02_trigger_nasdaq.pine`), `preset.yaml`, `README.md`
- `docs/01_trading_playbook.md` — Reverse-engineered ICT trading SOP ("Cara Bermain")
- `docs/02_audit_and_evaluation.md` — Line-by-line technical/ICT audit & P0–P2 development roadmap
- `docs/03_xauusd_vs_nasdaq_guide.md` — XAUUSD vs NASDAQ comparison & calibration matrix
- `backtest/` — Planned `strategy()` mirror for quantitative validation
- `scripts/` — Planned build & static lint automation

## Run / Test
- Validate YAML presets: `python3 -c "import yaml, glob; [yaml.safe_load(open(f)) for f in glob.glob('pairs/*/preset.yaml')]"`
- Verify Pine Script compilation: Paste target `.pine` files from `pairs/<pair>/` into TradingView Pine Editor (Pine v6).
