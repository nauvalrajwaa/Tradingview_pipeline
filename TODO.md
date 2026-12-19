# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Re-run all 8 XAUUSD M5 chunks (`Sep 2025 – Dec 2026`) with **Reset Settings** on `03_backtest_xauusd.pine` v3.1 (`Mode Alignment Bias HTF = 4H + 1H Aligned`, matched broker `FX:XAUUSD`+`FX:XAGUSD` or `OANDA:XAUUSD`+`OANDA:XAGUSD`, `Commission = 0.003%`, `Slippage = 20` ticks) into `backtest/exports/xauusd/m5/v31_4h1h/`

## To Do
- [ ] Run clean 1-lever A/B tests on the 14.6-month `4H + 1H` v3.1 benchmark: (1) `en_ldnc_kz = false` (`1/9` OOS+IS dead weight), (2) `min_sl_atr = 0.8–1.0` vs `0.6`, (3) `tCISD / iFVG Dulu` vs `FVG Dulu` (and verify `tCISD BUY vs SELL` under `4H+1H`), (4) bar-by-bar `be_trigger_mode = 1:1 R` vs `TP1 Hit`
- [ ] Collect & analyze NASDAQ (`OANDA:NAS100USD`) multi-chunk exports in `backtest/exports/nasdaq/m5/`

## Done
- [x] 2026-12-20 Audited 8 continuous XAUUSD M5 v3.1 chunks (`Sep 29, 2025 – Dec 19, 2026`, `N = 162`), fixed `'Open'` boundary leg parsing & chronological months in `scripts/analyze_backtest.py`, uncovered TradingView's silent `4H Only` shift, verified 0 directional bugs in `core/backtest_lite.pine`, and published `backtest/reports/xauusd_m5_v31_evaluation.md`
- [x] 2026-12-20 Implemented & hostile-audited **Phase R5 & R6** (`core/trigger_position.pine` v6.3 + `core/backtest_lite.pine` v3.1 + `core/compass_map.pine` `sb_scope` parity, `be_safe` & webhook alert hardening), updated `preset.yaml` / `build_pairs.py` / `lint_pine.py`, rebuilt all 6 pair bundles, and passed `lint_pine.py` (`10/10` clean)
- [x] 2026-12-20 Created structured `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` & `backtest/reports/`, organized all 4 continuous XAUUSD M5 `.xlsx` chunks (`May 11 – Dec 19, 2026`), built zero-dependency multi-chunk analyzer `scripts/analyze_backtest.py`, and generated full trade-by-trade & statistical report `backtest/reports/xauusd_m5_report.md` (`N = 32` setups)
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, & 17-row dashboard; passed hostile Pine v6 audit (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision
