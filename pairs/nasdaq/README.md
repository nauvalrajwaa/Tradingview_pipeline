# Pair 2 — NASDAQ (`US100` / `NAS100` / `NQ`) — Compass v3 / Trigger v6.2 / Backtest Strat v3

Folder ini berisi 3 skrip siap copy-paste yang **sudah dikalibrasi penuh untuk Indeks NASDAQ** (Live: `01` + `02`; Backtest & Strategy Tester: `03`), dibangun otomatis dari `core/` + `pairs/nasdaq/preset.yaml`:

- `01_compass_nasdaq.pine` — `NQ.Comp` (Funded Compass v3 — Slot 1 Live)
- `02_trigger_nasdaq.pine` — `NQ.Trig` (Funded Trigger v6.2 Ultra-Fast — Slot 2 Live)
- `03_backtest_nasdaq.pine` — `NQ.BT` (**Funded Backtest Strat v3 `strategy()`** — Full Anotasi + 3 Sesi `Asia/LDN/NY` + Strategy Tester CSV + Dashboard 17-baris)
- `preset.yaml` — Seluruh parameter default khusus NASDAQ

## Ringkasan Preset Default NASDAQ (CFD Real-Time Safe)
- **Kill Zones Index (NY)**: London (`02:00–05:00`), **NY AM Index (`08:30–11:00`)**, **NY PM Index (`13:30–16:00`)**, Silver Bullet (`03–04`, `10–11`, `14–15`), **ICT Macros** (`09:50`, `10:50`, `13:50`, `15:15`). `Asia KZ` default off untuk eksekusi (tetap melacak `Asia H/L` sebagai ERL).
- **Anchor & ERL Indeks**: `TDO (00:00 NY)`, `08:30 NY Open`, **`09:30 NY Equity Cash Open`**, **`Prev RTH H/L (09:30–16:00)`**, `NY PM H/L`, dan `NWOG`/`NDOG`.
- **Daily Gatekeeper Adaptif Index**: `Hard Block` (bisa diubah ke `Soft Warning`/`Off`), `ADR = CAUTION >= 100%` (tidak mematikan trend day NY PM), `S&D PD = AVOID`, `S&D Asia = CAUTION` (min lebar `20% ADR`), `Fri PM >= 12:00 NY`.
- **GxT Triad SMT (3 Aset CFD Real-Time)**:
  - Default `OANDA:NAS100USD` (chart) + **`OANDA:SPX500USD`** (`Comp1`) + **`OANDA:US30USD`** (`Comp2`) — bebas delay 10 menit futures CME di akun Free/Essential!
  - Mendukung penuh **`SSMT` (`4H`/`1H`/`90m`)**, filter **`Close Proximity` (`20%`)**, **`Manipulation` vs `Deep Manipulation`**, **`SMT Break Reversal` (Triad 2-vs-1)**, dan **`Strength Switch (SS PSP 2-Bar)`**.
  - Jika memakai broker lain, ganti ke triad CFD broker Anda (mis. `PEPPERSTONE:NAS100` + `US500` + `US30` atau `CAPITALCOM:US100` + `US500` + `US30`).
- **Entry/SL/TP**: `Smooth ATR` aktif (`max(ATR14, 0.8×ATR50)`) untuk anti-distorsi pembukaan `09:30 NY`, `disp_atr_mult = 0.70`, `run_atr_max = 1.35`, `FVG 50% CE`, `SL Buffer = 0.12×ATR`, **True Break-Even** saat hit TP1.
- **Backtest Strategy (`03_backtest_nasdaq.pine`)**: Siap 10.000 bar TradingView Essential (`calc_bars_count=0`), shading & label 3 sesi (`ASIA`/`LDN`/`NY AM`/`NY PM`), kontrol fleksibel `bias_inval_mode`, `bias_align_mode`, `sess_exp_scope`, `be_trigger_mode`, `tp1_qty_pct`, `max_fill_bars`, & ekspor CSV Strategy Tester.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs nasdaq && python3 scripts/lint_pine.py
```
