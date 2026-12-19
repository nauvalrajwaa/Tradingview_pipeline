# TODO.md — Tradingview_pipeline

## In Progress
- [ ] Await user sign-off on P0 bugfix + P1 XAUUSD/NASDAQ calibration roadmap

## To Do
- [ ] **P0**: Fix `f_htf_bias()` double-lag (`lookahead=barmerge.lookahead_on`) in both indicators
- [ ] **P0**: Fix `f_htf_irl_fvg()` real-time repainting (closed HTF bars only)
- [ ] **P0**: Implement true Break-Even (`lp_sl := lp_entry`) on TP1 hit
- [ ] **P0**: Clear invalidated SMT cycle memory (`last_bsmt_bar`/`last_ssmt_bar`) & add `comp_t == time` anti-phantom guard
- [ ] **P0**: Fix major logic bugs (free Narrative with `dol_p=na`, stale `down/up_run_open` + doji, `int_swp` overwriting ERL, `min_fvg_atr` + unmitigated FVG, `not in_s` in `f_track_sess_erl`, `sd_tp2 > sd_tp1` guard, ATR/point SL buffer, rising-edge `daily_avoid` alert)
- [ ] **P1**: Add `Auto`/`XAUUSD`/`NASDAQ` presets (Index KZs `08:30–11:00` & `13:30–16:00`, `08:30`/`09:30` Open, Prev RTH H/L, NWOG/NDOG, ICT Macros, Free-safe CFD SMT peer `SPX500`/`US500`, relaxed NASDAQ ADR/S&D Asia)
- [ ] **P1**: Optimize Entry/TP/SL engine (ATR/point SL buffer, max SL guard, TP cap vs ADR/DOL obstacle guard, optional 50% FVG CE / OTE entry, protect active `FILLED` plan from silent overwrite, session-aware limit expiry)
- [ ] **P1**: Mirror lightweight Daily/KZ/ADR/S&D gatekeeper inside `2.Trigger`, sync sessions & right-margin label lanes (position sizing stays external)
- [ ] **P2**: Refactor `trigger_position.pine` with Pine v6 UDTs/methods, add `scripts/build_pairs.py` + `scripts/lint_pine.py`, and create `backtest/` `strategy()` mirror

## Done
- [x] 2026-12-19 Registered `Tradingview_pipeline` in `~/.agents/PROJECTS.md`
- [x] 2026-12-19 Audited `compass_map.pine` & `trigger_position.pine` and documented ICT playbook + evaluation (`docs/01..03`)
- [x] 2026-12-19 Created structured folder layout (`core/`, `pairs/xauusd/`, `pairs/nasdaq/`, `docs/`, `backtest/`, `scripts/`) and synced to GitHub
