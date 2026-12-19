# PROGRESS.md — Tradingview_pipeline

## Status
Structured multi-chunk backtest pipeline (`backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/`, `backtest/reports/`, and zero-dependency `scripts/analyze_backtest.py`) and completed full end-to-end audit of **4 continuous XAUUSD M5 chunks (`May 11 – Dec 19, 2026`, 7.3 months, `N = 32` setups: `+24.55R`, 50.0% TP1+ WR, PF `2.54`, `-6.00R` MaxDD)**; uncovered 5 high-impact structural optimizations ready to execute on approval.

## Log (newest first)
- 2026-12-20 **Structured Multi-Chunk Backtest Folder & 7.3-Month (`4` Chunks, `N = 32` Setups) XAUUSD M5 Audit**:
  - Created `backtest/exports/{xauusd,nasdaq}/{m3,m5,m15}/` + `backtest/reports/`, organized all 4 split `.xlsx` chunks chronologically inside `backtest/exports/xauusd/m5/` (gitignored locally), and built zero-dependency `scripts/analyze_backtest.py`.
  - Generated `backtest/reports/xauusd_m5_report.md` (`May 29 – Dec 18, 2026`, 64 legs = 32 unique setups, 0 duplicates):
    1. **Core Sessions (`LDN + LDN/SB + NY-AM`) vs Non-Core (`ASIA + LDNC + NY/SB`)**: Core produced **`+22.84R` (93% of all profit), `70.6% WR (12/17)`, PF `5.58`, MaxDD `-1.00R`, Max Loss Streak `1`** vs Non-Core **`+1.71R`, `26.7% WR (4/15)`, PF `1.16`, MaxDD `-5.00R`, Max Loss Streak `5`** (4 Asia losers floated `+0.90R–+1.68R` then died at London Open).
    2. **Micro-SL & Inflated StdDev Target Bug (`FVG50` vs `tCISD`)**: `tCISD` achieved **`61.1% WR`, `+20.41R`, PF `3.92`** vs `FVG50` **`35.7% WR`, `+4.14R`, PF `1.46`** because deep `FVG50` entries had no `min_sl_atr` floor (4 trades had `SL < $3.00`, down to `$0.27`, 0/4 WR!) and uncapped `-2.0/-2.5 SD` targets inflated `R1` to `4.6R–7.5R` (`#18` floated `+2.76R` then SL!) and `R2` to `4.4R–10.3R` (`Plan R2 <= 4.0R`: **`+25.65R`, `70.6% WR`, PF `6.14`** vs `Plan R2 > 4.0R`: **`-1.10R`, `26.7% WR`, PF `0.90`**).
    3. **Secondary Symbol 10K Cutoff (`May–Oct` SMT Blindness)**: Chunks 1–3 (`May 11 – Oct 26`, 22 setups) had `0/22` SMT because Essential capped `request.security("OANDA:XAGUSD")` to the most recent 10K bars; Chunk 4 (`Oct 26 – Dec 19`, 10 setups, active SMT) hit `70% WR`, `+13.85R`, PF `5.63` (`MANIP` 5/6 = `83.3% WR`, `+11.02R`, PF `12.04`).
    4. **Cross-Broker Mismatch & Zero Friction**: Chart `FX:XAUUSD` vs `OANDA:XAGUSD`; `Commission = 0` / `Slippage = 0` (under `1.5×–2.0×` realistic cost `-0.15R/-0.20R`, edge remains positive at `+19.75R / +18.15R`, PF `2.07 / 1.95`).
- 2026-12-20 Upgraded `core/backtest_lite.pine` → **Funded Backtest Strat v3 (`strategy()`, Essential 10K ready)** with 3-session annotations (`Asia`/`London`/`NY`), flexible optimization controls, CSV diagnostic comments, and 17-row dashboard; passed hostile Pine v6 audit & rebuilt all 6 pair bundles.
- 2026-12-19 Optimized `core/trigger_position.pine` to **v6.2 Ultra-Fast** and executed full **R0–R4** revision.

## Decisions
- Keep raw TradingView `.xlsx`/`.csv` chunks under `backtest/exports/<pair>/<tf>/` gitignored while committing folder scaffolding (`.gitkeep`), `scripts/analyze_backtest.py`, and Markdown reports under `backtest/reports/`.
- Recommend structural code fixes (`min_sl_atr` floor, universal `max_tp1_rr` / `max_tp2_rr` caps on `-2.0/-2.5 SD` targets, `tCISD/iFVG` entry priority or `FVG Outer Edge` testing, and `LDN + NY-AM` focus for XAUUSD) and ask user approval before applying code changes + ingesting any remaining Jan–May chunks / NASDAQ chunks.
