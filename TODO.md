# TODO.md — Tradingview_pipeline

## In Progress
- [ ] User test of `03_backtest_xauusd.pine` & `03_backtest_nasdaq.pine` (Backtest Full v2) and `02_trigger_*.pine` (v6.2) on TradingView Free M3/M5 charts (verify zero 20s timeout at 1,500–3,000 bars and `d_adr` non-`na`)

## To Do
- [ ] Run quantitative A/B backtest comparison across `Full Packed` / `Stats Only` + `backtest/strategy_mirror.pine` (`Rank S` vs `A`, `FVG Edge` vs `50% CE` vs `OTE`, `Strict Close Proximity` on/off)
- [ ] Adjust `broker_family` / `sym_comp1` / `sym_comp2` in `pairs/*/preset.yaml` if user prefers a broker feed other than OANDA, then run `python3 scripts/build_pairs.py && python3 scripts/lint_pine.py`

## Done
- [x] 2026-12-19 Eliminated TradingView Free M3/M5 20s timeout: optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** (`calc_bars_count=2000`, `4–6` dynamic `request.security()`, `in_warm_win` gating, zero compact churn, dirty-checked SMT overlap) and rebuilt `core/backtest_lite.pine` into **Funded Backtest Full v2** (`calc_bars_count=3000`, Deferred Drawing, 4 full-annotation modes, `bt_offset_bars` sliding window, 14-row `BacktestStats` dashboard); passed hostile Pine v6 & parity audit + enhanced `lint_pine.py` (10/10 clean)
- [x] 2026-12-19 Fixed Pine v6 compiler errors (`CE10123` `nz(bool)` + `shorttitle <= 10` chars) and added static lint guards
- [x] 2026-12-19 Executed **R0 (P0)**: Fixed `f_htf_bias()` double-lag (`lookahead_on`), `f_htf_irl_fvg()` closed-bar non-repainting, True BE (`plan.sl` move on TP1), SMT invalid reset + `time` parity, Narrative/tCISD/ERL/`not in_s`/rising-edge alerts
- [x] 2026-12-19 Executed **R1 (Entry/SL/TP)**: Added ATR/Points/Ticks SL buffer, `max_sl_atr` + Smooth ATR anti-09:30 NY, `min_fvg_atr` + unmitigated FVG + `Outer Edge`/`50% CE`/`OTE 0.65`, close DOL obstacle guard (`< min_rr`), `protect_active`, `sess_exp_limit`
- [x] 2026-12-19 Executed **R2 (GxT Triad SMT)**: Implemented 3-asset Triad (`Leading`/`Middle`/`Lagging`), `Close Proximity`, `Manipulation` vs latched `Deep Manipulation`, `SMT Break Reversal` (2-vs-1), 2-bar `Strength Switch (SS PSP)`, cross-cycle status preservation, and drawing ring-buffer
- [x] 2026-12-19 Executed **R3 (XAUUSD vs NASDAQ + Sync)**: Mirrored Gatekeeper (`Hard Block`/`Soft Warning`/`Off`) + Multi-TF bias + `ICT Macros` in `2.Trigger`, synced sessions & right-side label lanes (`6..40` vs `48+`), calibrated NASDAQ (`08:30–11:00`, `13:30–16:00`, `09:30` Open, `Prev RTH H/L`, `NWOG/NDOG`, Triad CFDs) and XAUUSD (`08:20` COMEX, `ADR 85%`)
- [x] 2026-12-19 Executed **R4 (P2)**: Refactored `core/trigger_position.pine` with 5 Pine v6 UDTs + 9 methods, created `scripts/build_pairs.py`, `scripts/lint_pine.py`, and `backtest/strategy_mirror.pine`, passed hostile Pine v6 audit & applied all 11 fixes
- [x] 2026-12-19 Registered `Tradingview_pipeline` in `~/.agents/PROJECTS.md` and synced initial repo + `docs/01..04`
