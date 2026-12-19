# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Re-run TradingView Strategy Tester (`pairs/xauusd/03_backtest_xauusd.pine` v3.1) on matched `OANDA:XAUUSD` + `OANDA:XAGUSD` with realistic commission & slippage to measure R5 structural impact (`min_sl_atr`, `max_tp1_rr`, `max_tp2_rr`, `sb_scope`)

## To Do
- [ ] Ingest remaining Jan–May 2026 XAUUSD chunks (for full 12-month sample) and NASDAQ chunks into `backtest/exports/` (matching chart & SMT broker `OANDA:XAUUSD` + `OANDA:XAGUSD` / `OANDA:NAS100USD`, with realistic commission & slippage)
- [ ] Run A/B backtests on `tCISD / iFVG Dulu` vs `FVG Outer Edge` and XAUUSD session preset tuning (`LDN + NY-AM` focus vs `ASIA`/`LDNC`)

## Done
- [x] 2026-12-20 Implemented & hostile-audited **Phase R5 & R6** (`core/trigger_position.pine` v6.3 + `core/backtest_lite.pine` v3.1 + `core/compass_map.pine` `sb_scope` parity, `be_safe` & webhook alert hardening), updated `preset.yaml` / `build_pairs.py` / `lint_pine.py`, rebuilt all 6 pair bundles, and passed `lint_pine.py` (`10/10` clean)
- [x] 2026-12-20 Created structured `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` & `backtest/reports/`, organized all 4 continuous XAUUSD M5 `.xlsx` chunks (`May 11 – Dec 19, 2026`), built zero-dependency multi-chunk analyzer `scripts/analyze_backtest.py`, and generated full trade-by-trade & statistical report `backtest/reports/xauusd_m5_report.md` (`N = 32` setups)
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, & 17-row dashboard; passed hostile Pine v6 audit (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision
