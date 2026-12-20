# TODO.md — Tradingview_pipeline

## In Progress
- [ ] **Fase E3 — Controlled Single-Lever A/B Matrix on XAUUSD M5 (`v3.2`, `Bias: 4H+1H`, `Cost: ON`, `smt_feed_tf = Chart TF (Default)` across full 8 chunks / 14.6m)**:
  - [ ] **Exp 1 (#1 Priority — Anti Micro-SL Floor)**: Export 8 chunks `min_sl_pct = 0.10` + `min_sl_action = "Skip Setup"` into `backtest/exports/xauusd/m5/v32_exp1_minsl_skip/` (targets `0/9` v3.1 + `0/4` v3.2 `<0.10%` failures & `3.3×` friction drag)
  - [ ] **Exp 2 (Entry Model)**: Export 8 chunks `entry_prio = "tCISD / iFVG Dulu"` (or `"tCISD / iFVG Saja (Tanpa FVG)"`) into `backtest/exports/xauusd/m5/v32_exp2_tcisd/`
  - [ ] **Exp 3 (Session / M15 IRL / BE)**: Export controlled single-lever runs (`en_ldnc_kz = false`, `en_asia_kz = false` vs `be_trigger_mode = "1:1 R"`, `irl_tf_in = "M15"`)

## To Do
- [ ] **Minor Pine Telemetry Fix**: Split `"MANIP"` vs `"SMT"` in `core/backtest_lite.pine` CSV comment (`f_classify_smt`) so future `.xlsx` exports distinguish true Manipulation (`MANIP`) from plain `SMT`
- [ ] **Fase E3.4 / E4 — Cross-Asset NASDAQ M5 Validation & Final Production Lock**: Export multi-chunk **NASDAQ (`OANDA:NAS100USD`)** M5 via `pairs/nasdaq/03_backtest_nasdaq.pine` (v3.2) into `backtest/exports/nasdaq/m5/` to reach `N >= 150–200`, verify OOS + IS + `1.5×–2.0×` friction survival, then lock only proven levers into `preset.yaml` and rebuild all bundles

## Done
- [x] 2026-12-20 **Fase E3.0**: Audited 5-chunk 9.1-month XAUUSD M5 `v3.2` (`60m` SMT + `Cost: ON`, `N = 41`, `+20.04R`, PF `1.82`) head-to-head against `v3.1 (4H+1H)`, quantified exact broker friction (`0.0537R/tr`, `3.3×` drag on `<0.10%` SL `0/4`, `p=0.0012`), proved `60m` SMT underperformed in unbiased `C1–C4` (`-3.55R` vs `+12.26R`), and published `backtest/reports/xauusd_m5_v32_60m_smt_evaluation.md`
- [x] 2026-12-20 **Fase E2**: Verified live on TradingView Essential M5 Replay (`Sep 2 – Oct 23, 2026`): fixed Bar Replay paused dashboard (`barstate.islast or barstate.islastconfirmedhistory`), proved `5m: 0%` → `15m: 42%` → **`30m: 98%`** (all 4H/1H/90m + `SS ✓ 4H`) → **`60m: 96%`** (4H/1H SMT across ~10 months)
- [x] 2026-12-20 **Fase E1**: Implemented & hostile-audited `Backtest Strat v3.2` + `Trigger v6.4` (baked realistic friction, `smt_feed_tf`, `irl_tf_in = "M15"`, `tCISD / iFVG Saja`, `min_sl_pct` floor, Row 17 anti-drift/SMT/cost diagnostics, H1/H2/M2/L2 audit fixes), updated presets/docs, rebuilt all 6 bundles (`lint_pine.py` 10/10 clean)
- [x] 2026-12-20 Audited clean 14.6-month 8-chunk XAUUSD M5 v3.1 (`4H + 1H Aligned`, `N = 59`), reconciled R5 improvement on May–Dec (`+24.55R → +27.86R`, PF `2.54 → 3.32`), audited blind OOS (`-7.76R`) vs IS (`+27.86R`), and published `backtest/reports/xauusd_m5_v31_4h1h_evaluation.md`
- [x] 2026-12-20 Audited 8 continuous XAUUSD M5 v3.1 chunks (`Sep 29, 2025 – Dec 19, 2026`, `N = 162`), fixed `'Open'` boundary leg parsing & chronological months in `scripts/analyze_backtest.py`, uncovered TradingView's silent `4H Only` shift, verified 0 directional bugs in `core/backtest_lite.pine`, and published `backtest/reports/xauusd_m5_v31_evaluation.md`
- [x] 2026-12-20 Implemented & hostile-audited **Phase R5 & R6** (`core/trigger_position.pine` v6.3 + `core/backtest_lite.pine` v3.1 + `core/compass_map.pine` `sb_scope` parity, `be_safe` & webhook alert hardening), updated `preset.yaml` / `build_pairs.py` / `lint_pine.py`, rebuilt all 6 pair bundles, and passed `lint_pine.py` (`10/10` clean)
- [x] 2026-12-20 Created structured `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` & `backtest/reports/`, organized all 4 continuous XAUUSD M5 `.xlsx` chunks (`May 11 – Dec 19, 2026`), built zero-dependency multi-chunk analyzer `scripts/analyze_backtest.py`, and generated full trade-by-trade & statistical report `backtest/reports/xauusd_m5_report.md` (`N = 32` setups)
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, & 17-row dashboard; passed hostile Pine v6 audit (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision
