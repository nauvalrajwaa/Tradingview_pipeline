# Pair 1 — XAUUSD (Gold) — Compass v3 / Trigger v6.2 / Backtest Full v2

Folder ini berisi 3 indikator siap copy-paste untuk chart **XAUUSD** (TradingView Free: pakai `01` + `02` untuk live, atau tukar Slot 2 ke `03` saat backtest), dibangun otomatis dari `core/` + `pairs/xauusd/preset.yaml`:

- `01_compass_xauusd.pine` — `XAU.Comp` (Funded Compass v3 — Slot 1 Live)
- `02_trigger_xauusd.pine` — `XAU.Trig` (Funded Trigger v6.2 Ultra-Fast — Slot 2 Live)
- `03_backtest_xauusd.pine` — `XAU.BT` (Funded Backtest Full v2 — Slot 2 Backtest Full Anotasi + Dashboard 14-baris)
- `preset.yaml` — Seluruh parameter default khusus XAUUSD

## Ringkasan Preset Default XAUUSD
- **Kill Zones (NY)**: Asia (`20:00–00:00`), London (`02:00–05:00`), NY AM (`07:00–10:00`), London Close (`10:00–12:00`), Silver Bullet (`03–04`, `10–11`, `14–15`).
- **Session Opens**: `TDO (00:00 NY)`, `08:20 NY (COMEX Gold)`, `08:30 NY (US Macro/News)`.
- **Daily Gatekeeper**: `Hard Block` (bisa diubah ke `Soft Warning` atau `Off`), `ADR AVOID >= 85%`, `S&D PD = AVOID`, `S&D Asia = CAUTION` (min lebar Asia `15% ADR`), `Fri PM >= 11:00 NY`.
- **Bias & Entry/SL/TP**: `4H + 1H Aligned`, Limit `FVG 50% CE` (bisa diubah ke `Outer Edge` / `OTE 0.65`), `SL Buffer = 0.15×ATR`, `Max SL = 3.5×ATR`, **True Break-Even** (`+0.02×ATR` saat hit TP1), `DOL Obstacle = Warn Only`.
- **SMT**: Default **`Pair (2 Aset)`** (`OANDA:XAGUSD`, hanya 5 `request.security()` karena `Comp2` di-skip secara dinamis), dengan `Comp2 = TVC:DXY` (`inv_comp2 = true`) siap aktif kapan saja jika Anda ubah `Mode Mesin SMT` ke `Triad (GxT: 3 Aset)`.
- **Backtest M3/M5 Anti-Timeout**: Gunakan `03_backtest_xauusd.pine` (`calc_bars_count=3000`, mode `Full Packed ~80 Trade` / `Full Classic ~42 Trade` / `Compact` / `Stats Only`, dan `bt_offset_bars` untuk geser jendela historis).

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs xauusd && python3 scripts/lint_pine.py
```
