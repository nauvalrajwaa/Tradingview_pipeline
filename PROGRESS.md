# PROGRESS.md — Tradingview_pipeline

## Status
Full phased revision plan (`docs/04_revision_plan.md`, R0–R4) drafted incorporating P0 fixes, TP/SL optimization (external sizing), GxT Triad SMT (`SSMT` + `SMT Break Reversal` + `Strength Switch / SS PSP`), and XAUUSD/NASDAQ calibration; awaiting user approval to begin implementation.

## Log (newest first)
- 2026-12-19 Downloaded and studied `@utccommunity` (`#gxt`) videos (`SMT Break Reversal` + `Strength Switch / SS PSP`); authored full R0–R4 revision plan in `docs/04_revision_plan.md`.
- 2026-12-19 User scope decision: keep position sizing external (Pine scripts focus strictly on rule validation, Entry, TP, SL, and lifecycle); prioritize NASDAQ-specific calibration and TP/SL optimization.
- 2026-12-19 Completed full line-by-line audit of `compass_map.pine` (549 lines) and `trigger_position.pine` (2,374 lines), structured repo for XAUUSD & NASDAQ, wrote `docs/01..03`, initialized Git and synced to `nauvalrajwaa/Tradingview_pipeline`.
- 2026-12-19 Initialized PROJECT.md, PROGRESS.md, TODO.md and registered project in `~/.agents/PROJECTS.md`.

## Decisions
- Exclude position sizing from Pine Script indicators — user manages lot/risk sizing externally; scripts focus strictly on rule enforcement, Entry, TP, SL, and trade lifecycle (rejected: embedding lot/DD calculator inside `2.Trigger`).
- Keep `core/` as Single Source of Truth + `pairs/<pair>/` ready-to-paste bundles + `preset.yaml` — avoids long-term drift across 4 TV Free files while staying 100% paste-ready for TradingView (rejected: 2 isolated manual forks without a shared core, or merging into 1 monolithic indicator that hits 500 drawing limits faster).
- Preserve baseline Pine v6 files byte-identical on initial commit before P0 fixes — ensures clean Git diff and lets user approve P0/P1 changes first (rejected: silently modifying live strategy logic during initial structuring).
