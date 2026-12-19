# TODO.md — Tradingview_pipeline

## In Progress
- [ ] User compile & Bar Replay verification in TradingView Pine Editor (Pine v6) on XAUUSD and NASDAQ charts

## To Do
- [ ] Run TradingView Strategy Tester with `backtest/strategy_mirror.pine` on XAUUSD and NASDAQ (compare `Rank S` vs `A`, `FVG Edge` vs `50% CE` vs `OTE`, `Strict Close Proximity` on/off)
- [ ] Adjust `broker_family` / `sym_comp1` / `sym_comp2` in `pairs/*/preset.yaml` if user prefers a broker feed other than OANDA, then run `python3 scripts/build_pairs.py && python3 scripts/lint_pine.py`

## Done
- [x] 2026-12-19 Built fast anti-timeout backtest indicator (`core/backtest_lite.pine` → `03_backtest_xauusd.pine` / `03_backtest_nasdaq.pine`) and optimized `core/trigger_position.pine` (v6.1 Fast) + `backtest/strategy_mirror.pine` (26→3 tz calls/bar, 8→7 `request.security`, dirty-checked SMT, `BacktestStats` UDT)
- [x] 2026-12-19 Fixed Pine v6 `CE10123` (`nz(bool)`) and `SHORT_TITLE_TOO_LONG` (`<= 10` chars) and added automated lint rules in `scripts/lint_pine.py`
- [x] 2026-12-19 Executed **R0 (P0)**: Fixed `f_htf_bias()` double-lag (`lookahead_on`), `f_htf_irl_fvg()` closed-bar non-repainting, True BE (`plan.sl` move on TP1), SMT invalid reset + `time` parity, Narrative/tCISD/ERL/`not in_s`/rising-edge alerts
- [x] 2026-12-19 Executed **R1 (Entry/SL/TP)**: Added ATR/Points/Ticks SL buffer, `max_sl_atr` + Smooth ATR anti-09:30 NY, `min_fvg_atr` + unmitigated FVG + `Outer Edge`/`50% CE`/`OTE 0.65`, close DOL obstacle guard (`< min_rr`), `protect_active`, `sess_exp_limit`
- [x] 2026-12-19 Executed **R2 (GxT Triad SMT)**: Implemented 3-asset Triad (`Leading`/`Middle`/`Lagging`), `Close Proximity`, `Manipulation` vs latched `Deep Manipulation`, `SMT Break Reversal` (2-vs-1), 2-bar `Strength Switch (SS PSP)`, cross-cycle status preservation, and 20-pair drawing ring-buffer
- [x] 2026-12-19 Executed **R3 (XAUUSD vs NASDAQ + Sync)**: Mirrored Gatekeeper (`Hard Block`/`Soft Warning`/`Off`) + Multi-TF bias + `ICT Macros` in `2.Trigger`, synced sessions & right-side label lanes (`6..40` vs `48+`), calibrated NASDAQ (`08:30–11:00`, `13:30–16:00`, `09:30` Open, `Prev RTH H/L`, `NWOG/NDOG`, Triad CFDs) and XAUUSD (`08:20` COMEX, `ADR 85%`)
- [x] 2026-12-19 Executed **R4 (P2)**: Refactored `core/trigger_position.pine` with 5 Pine v6 UDTs + 9 methods, created `scripts/build_pairs.py`, `scripts/lint_pine.py`, and `backtest/strategy_mirror.pine`, passed hostile Pine v6 audit & applied all 11 fixes
- [x] 2026-12-19 Registered `Tradingview_pipeline` in `~/.agents/PROJECTS.md` and synced initial repo + `docs/01..04`
