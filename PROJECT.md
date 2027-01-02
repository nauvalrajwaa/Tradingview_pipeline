# PROJECT.md — Tradingview_pipeline

## What
Rule-based ICT + GxT Triad SMT + CRT + OB/Volume Profile TradingView Pine Script v6 indicator, pure chart-map annotator, & strategy backtest pipeline built for Funded account discipline (live execution: `01_compass` v3 & `v4` + `indicators/01_trigger_single` v6.5 & `v6.6` + `indicators/02_trigger_mtf` v1.0 & `v1.1`; **pure non-dictating chart maps**: `maps/01_ict_map_mtf_*_v10` [`overlay=false` + `force_overlay=true`, single-source HTF Orderflow Bias v2, `Zone P/D`, `EQH`/`EQL`, MTF `M15>M5>M3`, clean `H1`/`H4` GAP + Show/Hide, GxT SMT, QBox, Telegram alerts] & **`maps/02_ob_vp_map_*_v10`** [`overlay=true`, Strict ICT OB/Breaker + OB-Internal VP `OB-POC`/Delta + Macro/Session VP `VAH`/`POC`/`VAL`/`pPOC` + 1-click Show/Hide]; backtesting/optimization: `strategies/01_backtest_single` v3.3 + `strategies/02_backtest_mtf` v1.1 + standalone `pairs/xauusd/strategies/03_backtest_crt_xauusd.pine` `XAU.CRT`), calibrated for **XAUUSD (Gold)** and **NASDAQ (`US100`/`NAS100`)**.

## Stack & Tools
- TradingView **Pine Script v6** (`indicator()` Compass v3/v4 / Single Trigger v6.5 & v6.6 / MTF Trigger v1.0 & v1.1 / **Pure ICT Map v1.0** / **Pure OB & Volume Profile Map v1.0** + `strategy()` Backtest Single v3.3 / MTF v1.1 / CRT Strategy v1.0 & legacy mirror)
- YAML parameter presets (`pairs/<pair>/preset.yaml`)
- Python 3 build & static lint pipeline (`scripts/build_pairs.py`, `scripts/lint_pine.py`)
- Git + GitHub (`https://github.com/nauvalrajwaa/Tradingview_pipeline.git`)

## Key Paths
- `core/` — Single Source of Truth (`compass_map.pine` v3 & `compass_map_v4.pine` v4 [27 `@preset:` keys]; `trigger_position.pine` v6.5 & `trigger_position_v66.pine` v6.6 [48 keys]; `mtf_trigger.pine` v1.0 & `mtf_trigger_v11.pine` v1.1 [48 keys]; `ict_map_mtf_v10.pine` v1.0 Pure ICT Map [31 keys]; **`ob_vp_map_v10.pine` v1.0 Pure OB + Volume Profile Map** [8 keys, `overlay=true`]; `backtest_lite.pine` v3.3 & `mtf_backtest.pine` v1.1 `strategy()` [55 keys])
- `pairs/xauusd/` — Gold ready-to-paste bundles (`01_compass_xauusd[_v4].pine`, `indicators/` [v6.5/v6.6 + v1.0/v1.1], **`maps/` [`01_ict_map_mtf_xauusd_v10.pine` + `02_ob_vp_map_xauusd_v10.pine`]**, `strategies/` [v3.3 + v1.1 + `03_backtest_crt_xauusd.pine`]), `preset.yaml`, `README.md`
- `pairs/nasdaq/` — NASDAQ ready-to-paste bundles (`01_compass_nasdaq[_v4].pine`, `indicators/` [v6.5/v6.6 + v1.0/v1.1], **`maps/` [`01_ict_map_mtf_nasdaq_v10.pine` + `02_ob_vp_map_nasdaq_v10.pine`]**, `strategies/` [v3.3 + v1.1]), `preset.yaml`, `README.md`
- `backtest/strategy_mirror.pine` — Legacy non-repainting Pine v6 `strategy()` reference
- `scripts/build_pairs.py` & `scripts/lint_pine.py` — Automated pair bundle builder (`20` bundles: `2` Compass + `4` indicators + `2` pure maps + `2` strategies per pair) & Pine v6 static linter (`32` `.pine` files, incl. UDT equality, CE10137/CE10163/CE10271/CE10272, `COMMA_VAR_DECL_RE`, `check_stateful_funcs_in_loops`, `INVALID_BUILTIN_RE`, `request.security_lower_tf`, zero `strategy.*` / zero Gatekeeper indicator guards, zero order-plan dictation guard on `maps/`, and `overlay=false` QT-pane vs `overlay=true` OB+VP map checks)
- `docs/01..05` — ICT Playbook, Initial Audit, XAUUSD vs NASDAQ Guide, R0–R4 Revision Plan, and Exhaustive Script Options & Annotations Reference (`docs/05_script_options_and_annotations.md`)
- `manuals/` — Pair-separated (`xauusd/`, `nasdaq/`) & script-separated (`01_compass/`, `02_trigger/`) Indonesian user manuals (`2` Markdown files + `1` combined A4 PDF per script, generated reproducibly via `scripts/build_manuals.py`)

## Run / Test
- Build all 20 pair bundles: `python3 scripts/build_pairs.py`
- Lint all 32 Pine Script files & preset parity: `python3 scripts/lint_pine.py`
- Build all 4 combined manual PDFs: `python3 scripts/build_manuals.py`
- Python syntax check: `python3 -m py_compile scripts/build_pairs.py scripts/lint_pine.py scripts/analyze_backtest.py scripts/build_manuals.py`
- TradingView verification: Paste generated `.pine` bundles into TradingView Pine Editor (Pine v6) & export Strategy Tester List of Trades CSV from `strategies/*.pine`.
