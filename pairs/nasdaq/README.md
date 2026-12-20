# Pair 2 — NASDAQ (`US100` / `NAS100` / `NQ`) — Compass v3 / Trigger v6.4 / Backtest Strat v3.2

Folder ini berisi 3 skrip siap copy-paste yang **sudah dikalibrasi penuh untuk Indeks NASDAQ** (Live: `01` + `02`; Backtest & Strategy Tester: `03`), dibangun otomatis dari `core/` + `pairs/nasdaq/preset.yaml`:

- `01_compass_nasdaq.pine` — `NQ.Comp` (Funded Compass v3 — Slot 1 Live, `sb_scope` sinkron)
- `02_trigger_nasdaq.pine` — `NQ.Trig` (Funded Trigger v6.4 — Slot 2 Live, `calc_bars_count=0`, `min_sl_atr`/`min_sl_pct`, `max_tp1/2_rr`, `M15` IRL, `tCISD Saja`, Dynamic Webhook Alert)
- `03_backtest_nasdaq.pine` — `NQ.BT` (**Funded Backtest Strat v3.2 `strategy()`** — Full Anotasi + 3 Sesi `Asia/LDN/NY` + Default Friction `0.002% / 10 ticks` + `smt_feed_tf` + Dashboard Diagnostik 18-baris)
- `preset.yaml` — Seluruh parameter default khusus NASDAQ

## Ringkasan Preset Default NASDAQ (CFD Real-Time Safe)
- **Kill Zones Index (NY)**: London (`02:00–05:00`), **NY AM Index (`08:30–11:00`)**, **NY PM Index (`13:30–16:00`)**, Silver Bullet (`03–04`, `10–11`, `14–15`), **ICT Macros** (`09:50`, `10:50`, `13:50`, `15:15`). `Asia KZ` default off untuk eksekusi (tetap melacak `Asia H/L` sebagai ERL).
- **Anchor & ERL Indeks**: `TDO (00:00 NY)`, `08:30 NY Open`, **`09:30 NY Equity Cash Open`**, **`Prev RTH H/L (09:30–16:00)`**, `NY PM H/L`, dan `NWOG`/`NDOG`.
- **Daily Gatekeeper Adaptif Index**: `Hard Block` (bisa diubah ke `Soft Warning`/`Off`), `ADR = CAUTION >= 100%` (tidak mematikan trend day NY PM), `S&D PD = AVOID`, `S&D Asia = CAUTION` (min lebar `20% ADR`), `Fri PM >= 12:00 NY`.
- **GxT Triad SMT (3 Aset CFD Real-Time)**:
  - Default `OANDA:NAS100USD` (chart) + **`OANDA:SPX500USD`** (`Comp1`) + **`OANDA:US30USD`** (`Comp2`) — bebas delay 10 menit futures CME di akun Free/Essential!
  - Mendukung penuh **`SSMT` (`4H`/`1H`/`90m`)**, filter **`Close Proximity` (`20%`)**, **`Manipulation` vs `Deep Manipulation`**, **`SMT Break Reversal` (Triad 2-vs-1)**, dan **`Strength Switch (SS PSP 2-Bar)`**.
  - Jika memakai broker lain, ganti ke triad CFD broker Anda (mis. `PEPPERSTONE:NAS100` + `US500` + `US30` atau `CAPITALCOM:US100` + `US500` + `US30`).
- **Entry/SL/TP**: `Smooth ATR` aktif (`max(ATR14, 0.8×ATR50)`) untuk anti-distorsi pembukaan `09:30 NY`, `disp_atr_mult = 0.70`, `run_atr_max = 1.35`, HTF IRL default `H1` (opsi `M15`/`H1`/`4H`/`Daily`), `FVG 50% CE` (opsi `tCISD / iFVG Dulu` & `tCISD / iFVG Saja`), `SL Buffer = 0.12×ATR`, `Min SL = 0.6×ATR` (+ opsi `min_sl_pct`), cap universal `TP1 <= 3.0R` / `TP2 <= 4.0R`, **True Break-Even** saat hit TP1.
- **Backtest Strategy (`03_backtest_nasdaq.pine`)**: Siap 10.000 bar TradingView Essential (`calc_bars_count=0`), default friction realistis (`0.002%` komisi + `10` ticks slippage), opsi **`smt_feed_tf`** (`Chart | 15m | 30m | 60m`) + baris diagnostik `Bias / SMT Sync % / Cost`, serta ekspor CSV/XLSX Strategy Tester.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs nasdaq && python3 scripts/lint_pine.py
```
