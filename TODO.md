# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Run 3 controlled single-lever A/B tests on `03_backtest_xauusd.pine` v3.1 (`4H + 1H Aligned`, `Commission = 0.003%`, `Slippage = 20` ticks): (1) `entry_prio = "tCISD / iFVG Dulu"`, (2) `min_sl_atr = 0.8` & `1.0` (`Perluas SL` vs `Skip Setup`), (3) `en_ldnc_kz = false` (and separately `en_asia_kz = false` vs `ASIA + be_trigger_mode = "1:1 R"`)

## To Do
- [ ] Export **XAUUSD M15** (`03_backtest_xauusd.pine` v3.1, 10K bars ≈ 14–15 months in 1 chart with 100% live `FX:XAGUSD` SMT) into `backtest/exports/xauusd/m15/` to test SMT value without 10K secondary-symbol blindness
- [ ] Collect & analyze **NASDAQ (`OANDA:NAS100USD`)** M5 multi-chunk exports (`03_backtest_nasdaq.pine` v3.1) in `backtest/exports/nasdaq/m5/` to reach `N >= 150–200` cross-asset validation

## Done
- [x] 2026-12-20 Audited clean 14.6-month 8-chunk XAUUSD M5 v3.1 (`4H + 1H Aligned`, `N = 59`), reconciled R5 improvement on May–Dec (`+24.55R → +27.86R`, PF `2.54 → 3.32`), audited blind OOS (`-7.76R`) vs IS (`+27.86R`), and published `backtest/reports/xauusd_m5_v31_4h1h_evaluation.md`
- [x] 2026-12-20 Audited 8 continuous XAUUSD M5 v3.1 chunks (`Sep 29, 2025 – Dec 19, 2026`, `N = 162`), fixed `'Open'` boundary leg parsing & chronological months in `scripts/analyze_backtest.py`, uncovered TradingView's silent `4H Only` shift, verified 0 directional bugs in `core/backtest_lite.pine`, and published `backtest/reports/xauusd_m5_v31_evaluation.md`
- [x] 2026-12-20 Implemented & hostile-audited **Phase R5 & R6** (`core/trigger_position.pine` v6.3 + `core/backtest_lite.pine` v3.1 + `core/compass_map.pine` `sb_scope` parity, `be_safe` & webhook alert hardening), updated `preset.yaml` / `build_pairs.py` / `lint_pine.py`, rebuilt all 6 pair bundles, and passed `lint_pine.py` (`10/10` clean)
- [x] 2026-12-20 Created structured `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` & `backtest/reports/`, organized all 4 continuous XAUUSD M5 `.xlsx` chunks (`May 11 – Dec 19, 2026`), built zero-dependency multi-chunk analyzer `scripts/analyze_backtest.py`, and generated full trade-by-trade & statistical report `backtest/reports/xauusd_m5_report.md` (`N = 32` setups)
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, & 17-row dashboard; passed hostile Pine v6 audit (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision
