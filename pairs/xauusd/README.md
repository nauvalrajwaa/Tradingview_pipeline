# Pair 1 — XAUUSD (Gold) — v3 / v6.0

Folder ini berisi 2 indikator siap copy-paste untuk chart **XAUUSD** (Slot 1 & Slot 2 TradingView Free), dibangun otomatis dari `core/` + `pairs/xauusd/preset.yaml`:

- `01_compass_xauusd.pine` — `XAU.Comp` (v3, Slot 1 Live)
- `02_trigger_xauusd.pine` — `XAU.Trig` (v6.1 Fast, Slot 2 Live)
- `03_backtest_xauusd.pine` — `XAU.BT` (v1 Fast Backtest + Stats Dashboard, anti-timeout di akun Free untuk 5.000–10.000+ bar)
- `preset.yaml` — Seluruh parameter default khusus XAUUSD

## Ringkasan Preset Default XAUUSD
- **Kill Zones (NY)**: Asia (`20:00–00:00`), London (`02:00–05:00`), NY AM (`07:00–10:00`), London Close (`10:00–12:00`), Silver Bullet (`03–04`, `10–11`, `14–15`).
- **Session Opens**: `TDO (00:00 NY)`, `08:20 NY (COMEX Gold)`, `08:30 NY (US Macro/News)`.
- **Daily Gatekeeper**: `Hard Block` (bisa diubah ke `Soft Warning` atau `Off`), `ADR AVOID >= 85%`, `S&D PD = AVOID`, `S&D Asia = CAUTION` (min lebar Asia `15% ADR`), `Fri PM >= 11:00 NY`.
- **Bias & Entry/SL/TP**: `4H + 1H Aligned`, Limit `FVG 50% CE` (bisa diubah ke `Outer Edge` / `OTE 0.65`), `SL Buffer = 0.15×ATR`, `Max SL = 3.5×ATR`, **True Break-Even** (`+0.02×ATR` saat hit TP1), `DOL Obstacle = Warn Only`.
- **SMT**: Default **`Pair (2 Aset)`** (`OANDA:XAGUSD`), dengan `Comp2 = TVC:DXY` (`inv_comp2 = true`) siap aktif kapan saja jika Anda ubah `Mode Mesin SMT` ke `Triad (GxT: 3 Aset)`.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs xauusd && python3 scripts/lint_pine.py
```
