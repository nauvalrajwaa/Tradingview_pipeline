# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Await user approval on `docs/04_revision_plan.md` (R0–R4) + broker ticker & XAUUSD Triad / Gatekeeper preferences

## To Do
- [ ] **R0 (P0)**: Fix `f_htf_bias()` double-lag (`lookahead_on`), `f_htf_irl_fvg()` closed-bar non-repainting, True BE (`lp_sl := lp_entry`), SMT invalid reset + `time` parity guard, Narrative/tCISD/ERL/`not in_s`/rising-edge alert fixes
- [ ] **R1 (Entry/SL/TP)**: ATR/point SL buffer, `max_sl_atr` + anti-09:30 ATR distortion, `min_fvg_atr` + unmitigated FVG + `50% CE`/`OTE` options, DOL obstacle guard `< min_rr`, protect active `FILLED` plan, session-aware limit expiry
- [ ] **R2 (GxT Triad SMT)**: Implement 3-asset Triad (`Leading`/`Middle`/`Lagging`), `Close Proximity` filter, `Manipulation` vs `Deep Manipulation`, `SMT Break Reversal` (2-vs-1), `Strength Switch (SS PSP)`, and 20-item SMT drawing ring-buffer
- [ ] **R3 (XAUUSD vs NASDAQ + Sync)**: Mirror lightweight gatekeeper + multi-TF bias in `2.Trigger`, sync session inputs & right-side label lanes, add NASDAQ Index KZs (`08:30–11:00`, `13:30–16:00`), `08:30`/`09:30` Open, Prev RTH H/L, NWOG/NDOG, ICT Macros, and XAUUSD `08:20` COMEX marker
- [ ] **R4 (P2)**: Refactor `trigger_position.pine` with Pine v6 UDTs/methods, build `scripts/build_pairs.py` + `scripts/lint_pine.py`, and create `backtest/strategy_mirror.pine`

## Done
- [x] 2026-12-19 Studied `@utccommunity` `#gxt` videos (`SMT Break Reversal` & `Strength Switch / SS PSP`) and drafted `docs/04_revision_plan.md`
- [x] 2026-12-19 Registered `Tradingview_pipeline` in `~/.agents/PROJECTS.md`
- [x] 2026-12-19 Audited `compass_map.pine` & `trigger_position.pine` and documented ICT playbook + evaluation (`docs/01..03`)
- [x] 2026-12-19 Created structured folder layout (`core/`, `pairs/xauusd/`, `pairs/nasdaq/`, `docs/`, `backtest/`, `scripts/`) and synced to GitHub
