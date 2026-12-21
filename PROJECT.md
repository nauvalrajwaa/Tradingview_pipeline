# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT TradingView Pine Script v6 indicator & strategy backtest pipeline built for Funded account discipline (live execution: `01_compass` v3 + `indicators/01_trigger_single` v6.5 & **versioned `v6.6`** + `indicators/02_trigger_mtf` v1.0 & **versioned `v1.1`** using `overlay=false` + `force_overlay=true` for a dedicated `refs/qt.pine`-style stacked bottom-pane Quarterly Theory ribbon + on-chart `PQ H/L`, permanent on-track annotations with `min_annot_bars`, zero Gatekeeper clutter, 24 customizable high-contrast `grp_col` colors, visual-only counter-bias ERL & 2-bar `TS-2B` sweep annotations, `⚡EARLY` + `KZ✓`, HTF `iFVG` + `4H+1H` alignment tags, `#ID ▲BUY/▼SELL` setup identity + buffer delta without SL on ENTRY, Smart TF visibility hiding `M1` on `M5`/`M15` while keeping `M3`, bold `width=2` hierarchy without fading, `sync_vis_to_annot_win`, `compact_lbl`, separate sub-TF ring-buffer, `protect_scope`, `M5 ↔ M1` `TS (M1)` parity, dynamic webhook alerts, & `tCISD/iFVG` entry buffer; backtesting/optimization: `strategies/01_backtest_single` v3.3 + `strategies/02_backtest_mtf` v1.1 `strategy()` with full 10K Essential bars, 3-session annotations, `smt_feed_tf`, `min_sl_pct`, realistic default friction, and 18/22-row diagnostic dashboards), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3 / Single Trigger v6.5 & v6.6 / MTF Trigger v1.0 & v1.1 + `strategy()` Backtest Single v3.3 / MTF v1.1 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 with 27 `@preset:` keys; `trigger_position.pine` v6.5 & **`trigger_position_v66.pine` v6.6** `overlay=false`/`force_overlay=true` with 48 `@preset:` keys; `mtf_trigger.pine` v1.0 & **`mtf_trigger_v11.pine` v1.1** Unified MTF Live `indicator()` `overlay=false`/`force_overlay=true` with 48 `@preset:` keys; `backtest_lite.pine` v3.3 `strategy()` with 55 `@preset:` keys; `mtf_backtest.pine` v1.1 Unified Multi-TF `strategy()` with 55 `@preset:` keys)
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd.pine`, `indicators/01_trigger_single_xauusd.pine`, **`indicators/01_trigger_single_xauusd_v66.pine`**, `indicators/02_trigger_mtf_xauusd.pine`, **`indicators/02_trigger_mtf_xauusd_v11.pine`**, `strategies/01_backtest_single_xauusd.pine`, `strategies/02_backtest_mtf_xauusd.pine`), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq.pine`, `indicators/01_trigger_single_nasdaq.pine`, **`indicators/01_trigger_single_nasdaq_v66.pine`**, `indicators/02_trigger_mtf_nasdaq.pine`, **`indicators/02_trigger_mtf_nasdaq_v11.pine`**, `strategies/01_backtest_single_nasdaq.pine`, `strategies/02_backtest_mtf_nasdaq.pine`), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (14 bundles: Compass + 4 indicators [v6.5/v6.6 + v1.0/v1.1] + 2 strategies per pair; strips Gatekeeper keys on indicator bundles while preserving them for Compass & strategies) & Pine v6 static linter (22 `.pine` files, incl. UDT equality, CE10137/CE10271, `INVALID_BUILTIN_RE`, `request.security_lower_tf`, zero `strategy.*` / zero Gatekeeper indicator guards, and `overlay=false`/`force_overlay=true` discipline check)
- `docs/01..05` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, R0–R4 Revision Plan, and Exhaustive Script Options & Annotations Reference (`docs/05_script_options_and_annotations.md`)
- `manuals/` — Pair-separated (`xauusd/`, `nasdaq/`) & script-separated (`01_compass/`, `02_trigger/`) Indonesian user manuals (`2` Markdown files + `1` combined A4 PDF per script, generated reproducibly via `scripts/build_manuals.py`)

## Run / Test
- Build all 14 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 22 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Build all 4 combined manual PDFs: `python3 scripts/build_manuals.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py scripts/analyze_backtest.py scripts/build_manuals.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `strategies/*.pine`.
