# PROGRESS.md — Tradingview_pipeline

## Status
Completed R0–R4 + v6.1 Fast performance optimization (3 tz calls/bar vs 26, 7 `request.security`, dirty-checked SMT redraws, `in_calc_win` gating, compact `keep_hist`) and dedicated fast backtest scripts (`03_backtest_xauusd.pine` / `03_backtest_nasdaq.pine` built from `core/backtest_lite.pine`); all 10 Pine v6 files pass hardened linter.

## Log (newest first)
- 2026-12-19 Resolved TradingView Free timeout ("Script takes too long to execute") during backtesting/TF switching: created `core/backtest_lite.pine` (`BacktestStats` UDT + partial TP1/True BE stats dashboard + ring-buffer TP/SL boxes → `03_backtest_xauusd.pine` `XAU.BT` & `03_backtest_nasdaq.pine` `NQ.BT`), optimized `core/trigger_position.pine` (v6.1 Fast) & `backtest/strategy_mirror.pine` (pure-integer NY sessions: 26→3 tz calls/bar, Daily `request.security` merged 8→7, dirty-checked SMT redraws, `in_calc_win` gating, `bt_compact_hist`), and added Pine v6 global-scalar-mutation linter rule (`10/10` `.pine` clean).
- 2026-12-19 Fixed TradingView Pine v6 compiler errors (`CE10123` `nz(bool, false)` removed across `core/compass_map.pine` & `core/trigger_position.pine`; shortened `shorttitle` to <= 10 chars: `XAU.Comp`/`XAU.Trig`/`NQ.Comp`/`NQ.Trig`), added both rules to `scripts/lint_pine.py`, and rebuilt all 4 pair bundles.
- 2026-12-19 Executed full R0–R4 revision: upgraded `core/compass_map.pine` (v3) and `core/trigger_position.pine` (v6.0, 5 UDTs, GxT Triad SMT, True BE, Gatekeeper), built `scripts/build_pairs.py` + `scripts/lint_pine.py` + `backtest/strategy_mirror.pine`, passed hostile Pine v6 audit & applied all 11 audit fixes, rebuilt all 4 XAUUSD/NASDAQ bundles.
- 2026-12-19 Downloaded and studied `@utccommunity` (`#gxt`) videos (`SMT Break Reversal` + `Strength Switch / SS PSP`); authored full R0–R4 revision plan in `docs/04_revision_plan.md`.
- 2026-12-19 User scope decision: keep position sizing external (Pine scripts focus strictly on rule validation, Entry, TP, SL, and lifecycle); prioritize NASDAQ-specific calibration and TP/SL optimization.
- 2026-12-19 Completed initial audit (`v2`/`v5.3`), structured repo for XAUUSD & NASDAQ, wrote `docs/01..03`, initialized Git and synced to `nauvalrajwaa/Tradingview_pipeline`.

## Decisions
- Use `// @preset:<key>` inline markers in `core/*.pine` + `scripts/build_pairs.py` — keeps `core/*.pine` 100% valid standalone Pine v6 while deterministically generating 4 paste-ready bundles with zero drift (rejected: non-valid Jinja templates or manual 4-file editing).
- Default Free-tier-safe CFD Triad for NASDAQ (`OANDA:NAS100USD` + `OANDA:SPX500USD` + `OANDA:US30USD`) and Pair/optional-Triad for XAUUSD (`OANDA:XAGUSD` + optional `TVC:DXY` invert), plus `Hard Block`/`Soft Warning`/`Off` Gatekeeper — avoids 10m CME futures delay on TradingView Free while keeping every setting user-configurable.
- Exclude position sizing from Pine Script indicators — user manages lot/risk sizing externally; scripts focus strictly on rule enforcement, Entry, TP, SL, and trade lifecycle (rejected: embedding lot/DD calculator inside `2.Trigger`).
