# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Review 7.3-month (`N = 32` setups) XAUUSD M5 audit findings (`backtest/reports/xauusd_m5_report.md`) with user and decide which structural optimizations to implement next

## To Do
- [ ] Implement approved code-level optimizations in `core/trigger_position.pine` & `core/backtest_lite.pine`: (1) `min_sl_atr` floor (eliminate `< $3` / `$0.27` micro-SL), (2) universal `max_tp1_rr` / `max_tp2_rr` cap on StdDev targets (eliminate `4.6R–10.3R` over-extended targets), (3) test `tCISD / iFVG Dulu` vs `FVG Outer Edge`, (4) XAUUSD session preset tuning (`LDN + NY-AM` focus vs `ASIA`/`LDNC`)
- [ ] Ingest remaining Jan–May 2026 XAUUSD chunks (for full 12-month sample) and NASDAQ chunks into `backtest/exports/` (matching chart & SMT broker `OANDA:XAUUSD` + `OANDA:XAGUSD`, with realistic commission & slippage)

## Done
- [x] 2026-12-20 Created structured `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` & `backtest/reports/`, organized all 4 continuous XAUUSD M5 `.xlsx` chunks (`May 11 – Dec 19, 2026`), built zero-dependency multi-chunk analyzer `scripts/analyze_backtest.py`, and generated full trade-by-trade & statistical report `backtest/reports/xauusd_m5_report.md` (`N = 32` setups)
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, & 17-row dashboard; passed hostile Pine v6 audit (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision
