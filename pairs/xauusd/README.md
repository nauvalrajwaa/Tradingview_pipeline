# Pair 1 — XAUUSD (Gold) — Compass v3 / Trigger v6.4 / Backtest Strat v3.2

Folder ini berisi 3 skrip siap copy-paste untuk chart **XAUUSD** (Live: `01` + `02`; Backtest & Strategy Tester: `03`), dibangun otomatis dari `core/` + `pairs/xauusd/preset.yaml`:

- `01_compass_xauusd.pine` — `XAU.Comp` (Funded Compass v3 — Slot 1 Live, `sb_scope` sinkron)
- `02_trigger_xauusd.pine` — `XAU.Trig` (Funded Trigger v6.4 — Slot 2 Live, `calc_bars_count=0`, `min_sl_atr`/`min_sl_pct`, `max_tp1/2_rr`, `M15` IRL, `tCISD Saja`, Dynamic Webhook Alert)
- `03_backtest_xauusd.pine` — `XAU.BT` (**Funded Backtest Strat v3.2 `strategy()`** — Full Anotasi + 3 Sesi `Asia/LDN/NY` + Default Friction `0.003% / 20 ticks` + `smt_feed_tf` + Dashboard Diagnostik 18-baris)
- `preset.yaml` — Seluruh parameter default khusus XAUUSD

## Ringkasan Preset Default XAUUSD
- **Kill Zones (NY)**: Asia (`20:00–00:00`), London (`02:00–05:00`), NY AM (`07:00–10:00`), London Close (`10:00–12:00`), Silver Bullet (`sb_scope = Ikuti KZ Aktif`: `03–04` & `10–11 NY`; `14–15 NY` nonaktif karena `en_nypm_kz = false`).
- **Session Opens**: `TDO (00:00 NY)`, `08:20 NY (COMEX Gold)`, `08:30 NY (US Macro/News)`.
- **Daily Gatekeeper**: `Hard Block` (bisa diubah ke `Soft Warning` atau `Off`), `ADR AVOID >= 85%`, `S&D PD = AVOID`, `S&D Asia = CAUTION` (min lebar Asia `15% ADR`), `Fri PM >= 11:00 NY`.
- **Bias & Entry/SL/TP**: `4H + 1H Aligned`, HTF IRL default `H1` (opsi `M15`/`H1`/`4H`/`Daily`), Limit `FVG Dulu (ICT 2022)` (`50% CE`), **Pure ICT Swing SL (0% ATR)**: `Mode Buffer SL = Points (0.5)`, `min_sl_atr = 0`, `min_sl_pct = 0.10%` + **`Skip Setup`**, `Max SL = 3.5×ATR`, universal cap `TP1 <= 3.0R` / `TP2 <= 4.0R`, **True Break-Even** (`+0.02×ATR` saat hit TP1), `DOL Obstacle = Warn Only`.
- **SMT**: Default **`Pair (2 Aset)`** (**`FX:XAGUSD`** selaras dengan chart `FX:XAUUSD`; ganti ke `OANDA:XAGUSD` bila memakai chart OANDA), dengan `Comp2 = TVC:DXY` (`inv_comp2 = true`) siap aktif jika diubah ke `Triad (GxT: 3 Aset)`.
- **Backtest Strategy (`03_backtest_xauusd.pine`)**: Siap 10.000 bar TradingView Essential (`calc_bars_count=0`), default friction realistis (`0.003%` komisi + `20` ticks slippage), opsi **`smt_feed_tf`** (`Chart | 15m | 30m | 60m`) + baris diagnostik `Bias / SMT Sync % / Cost`, serta ekspor CSV/XLSX Strategy Tester.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs xauusd && python3 scripts/lint_pine.py
```
