# TODO.md — Tradingview_pipeline

## In Progress
- [ ] User runs `03_backtest_xauusd.pine` (`XAU.BT`) and `03_backtest_nasdaq.pine` (`NQ.BT`) on TradingView Essential (`M3` / `M5` / `M15`), exports Strategy Tester **List of Trades CSV**, and sends CSV for quantitative optimization

## To Do
- [ ] Analyze exported Strategy Tester CSV(s) in Python (MFE/MAE, holding time, 3-session `ASIA/LDN/NY`, Rank `S/A/B/C`, SMT type, `INVALID (BIAS)` / `EXPIRED` impact) and optimize parameters
- [ ] Sync winning optimization options (`bias_inval_mode`, `bias_align_mode`, `sess_exp_scope`, `be_trigger_mode`, calibrated `preset.yaml`) back into live `core/trigger_position.pine` (`02_trigger_*.pine`)
- [ ] (Optional Essential upgrade) Add dynamic `alert()` webhook payloads (Telegram/Discord) to `02_trigger_*.pine` and/or dedicated Slot 3 `GxT Triad SMT Monitor`

## Done
- [x] 2026-12-20 Converted `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`)** for TradingView Essential 10K bars: added **3-session annotations (`Asia`/`London`/`NY` shading, start labels, entry tags, CSV comments, 17-row dashboard)**, flexible optimization controls (`bias_align_mode`, `bias_inval_mode`, `sess_exp_scope`, `max_fill_bars`, `be_trigger_mode`, `tp1_qty_pct`, `Normalized 1R` sizing), updated `build_pairs.py`/`lint_pine.py`, passed hostile Pine v6 strategy audit & fixed all 9 findings, rebuilt all 6 pair bundles (`lint_pine.py` 10/10 clean)
- [x] 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** (`calc_bars_count=2000`, `4–6` dynamic `request.security()`, `in_warm_win` gating, zero compact churn, dirty-checked SMT overlap) and rebuilt full-annotation `backtest_lite.pine` v2
- [x] 2026-12-19 Fixed Pine v6 compiler errors (`CE10123` `nz(bool)` + `shorttitle <= 10` chars) and added static lint guards
- [x] 2026-12-19 Executed full **R0–R4** revision (`Compass v3`, `Trigger v6.0` w/ 5 UDTs, GxT Triad SMT, True BE, Gatekeeper, `build_pairs.py`, `lint_pine.py`, `strategy_mirror.pine`)
- [x] 2026-12-19 Registered `Tradingview_pipeline` in `~/.agents/PROJECTS.md` and synced initial repo + `docs/01..04`
