# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator, pure chart-map annotator, & strategy backtest pipeline built for Funded account discipline (live execution: `01_compass` v3 + `indicators/01_trigger_single` v6.5 & `v6.6` + `indicators/02_trigger_mtf` v1.0 & `v1.1`; **pure non-dictating chart map**: `maps/01_ict_map_mtf_*_v10` using `overlay=false` + `force_overlay=true` with zero BUY/SELL/ENTRY/SL/TP dictation, directional `dir_mode` filter, persistent H1 & H4 FVG + thin 50% CE line bounded only by `min_annot_bars`, MTF `M15>M5>M3` + `M1` fallback, Smart TF visibility, bold `width=2` hierarchy, `4H/1H/90m/15m` GxT SMT, session ERL/KZ, bottom-pane QT ribbon, and 10-row context-only panel; backtesting/optimization: `strategies/01_backtest_single` v3.3 + `strategies/02_backtest_mtf` v1.1 `strategy()`), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Single Trigger v6.5 & v6.6 / MTF Trigger v1.0 & v1.1 / **Pure ICT Map v1.0** + `strategy()` Backtest Single v3.3 / MTF v1.1 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 27 `@preset:` keys; `trigger_position.pine` v6.5 & `trigger_position_v66.pine` v6.6 with 48 `@preset:` keys; `mtf_trigger.pine` v1.0 & `mtf_trigger_v11.pine` v1.1 with 48 `@preset:` keys; **`ict_map_mtf_v10.pine` v1.0 Pure ICT Map Annotator** with 31 `@preset:` keys & zero BUY/SELL/ENTRY dictation; `backtest_lite.pine` v3.3 & `mtf_backtest.pine` v1.1 `strategy()` with 55 `@preset:` keys)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `indicators/` [v6.5/v6.6 + v1.0/v1.1], **`maps/01_ict_map_mtf_xauusd_v10.pine`**, `strategies/` [v3.3 + v1.1]), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `indicators/` [v6.5/v6.6 + v1.0/v1.1], **`maps/01_ict_map_mtf_nasdaq_v10.pine`**, `strategies/` [v3.3 + v1.1]), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (16 bundles: Compass + 4 indicators + 1 pure map annotator + 2 strategies per pair) & Pine v6 static linter (25 `.pine` files, incl. UDT equality, CE10137/CE10271, `INVALID_BUILTIN_RE`, `request.security_lower_tf`, zero `strategy.*` / zero Gatekeeper indicator guards, zero order-plan dictation guard on `maps/`, and `overlay=false`/`force_overlay=true` discipline check)
- `docs/01..05` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, R0–R4 Revision Plan, and Exhaustive Script Options & Annotations Reference (`docs/05_script_options_and_annotations.md`)
- `manuals/` — Pair-separated (`xauusd/`, `nasdaq/`) & script-separated (`01_compass/`, `02_trigger/`) Indonesian user manuals (`2` Markdown files + `1` combined A4 PDF per script, generated reproducibly via `scripts/build_manuals.py`)

## Run / Test
- Build all 16 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 25 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Build all 4 combined manual PDFs: `python3 scripts/build_manuals.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py scripts/analyze_backtest.py scripts/build_manuals.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `strategies/*.pine`.
