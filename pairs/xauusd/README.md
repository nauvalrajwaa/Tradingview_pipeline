# Pair 1 — XAUUSD (Gold)

Skrip siap copy-paste untuk chart **XAUUSD (`FX:XAUUSD`)**, dibangun otomatis dari `core/` + `pairs/xauusd/preset.yaml` dan dipisahkan tegas antara **Indikator** (alat bantu visual live, 0 sizing) dan **Strategi** (Strategy Tester / backtest):

## Struktur Folder
- `01_compass_xauusd.pine` — `XAU.Comp` (**Slot 1 Live**: Funded Compass v3 — HTF Bias, Gatekeeper, ERL & PO3)
- `indicators/` (**Slot 2 Live — Pilih Single-TF atau MTF, nol position sizing**)
  - `indicators/01_trigger_single_xauusd.pine` — `XAU.Trig` (Trigger Single-TF v6.5 + Kotak Quarter Horizontal + Buffer Entry tCISD/iFVG `10` pips)
  - `indicators/01_trigger_single_xauusd_v66.pine` — `XAU.Tr66` (Trigger Single-TF v6.6 + Setup `#ID`, Smart TF Visibility, & GAP H1/H4 Permanen + 50% CE)
  - `indicators/02_trigger_mtf_xauusd.pine` — `XAU.MTF.I` (Trigger MTF v1.0 `M15>M5>M3` + LTF Sweep Fallback + Kotak Quarter Horizontal + Buffer Entry tCISD/iFVG `10` pips)
  - `indicators/02_trigger_mtf_xauusd_v11.pine` — `XAU.M11` (Trigger MTF v1.1 + Setup `#ID`, Smart TF Visibility, & GAP H1/H4 Permanen + 50% CE)
- `maps/` (**Pure ICT Chart Map / Annotator — Tanpa Sinyal BUY/SELL & Tanpa Order Plan ENTRY/SL/TP**)
  - `maps/01_ict_map_mtf_xauusd_v10.pine` — `XAU.Map10` (ICT Map Annotator MTF v1.0: Filter Arah HTF, M15>M5>M3 Sweeps/tCISD/iFVG/MSS, GAP H1/H4 Permanen + 50% CE, GxT SMT 4H/1H/90m/15m, Session ERL, & QBox)
  - `maps/02_ob_vp_map_xauusd_v10.pine` — `XAU.OBVP` (ICT Order Block & Volume Profile Map v1.0: Strict ICT OB/Breaker + OB-Internal Volume Profile & OB-POC + Macro/Session VP VAH/POC/VAL/pPOC)
- `strategies/` (**Khusus Backtest & Ekspor `.xlsx` Strategy Tester**)
  - `strategies/01_backtest_single_xauusd.pine` — `XAU.BT` (Backtest Single-TF v3.3 + Kotak Quarter Horizontal + Buffer Entry tCISD/iFVG `10` pips)
  - `strategies/02_backtest_mtf_xauusd.pine` — `XAU.MTF` (Backtest MTF v1.1 `M15>M5>M3` + LTF Sweep Fallback + Kotak Quarter Horizontal + Buffer Entry tCISD/iFVG `10` pips)
- `preset.yaml` — Seluruh parameter default terbaik XAUUSD

## Ringkasan Preset Terbaik XAUUSD (Terkunci)
- **Bias & HTF IRL**: `4H + 1H Aligned`, HTF IRL default `H1` (opsi `M15`/`H1`/`4H`/`Daily`).
- **Entry & Buffer `tCISD/iFVG`**: Limit `FVG Dulu (ICT 2022)` (`50% CE`); khusus `tCISD` / `iFVG` tersedia **`Mode Buffer Entry = Points` (`1.0` = `10` pips / `$1.00`)** yang otomatis ter-clamp aman agar limit lebih mudah ter-fill tanpa melampaui `close`.
- **Pure ICT Swing SL (0% ATR)**: `Points = 0.5` (`$0.50`), `min_sl_atr = 0`, `min_sl_pct = 0.10%` + `Skip Setup`, `Max SL = 3.5×ATR`, cap `TP1 <= 3.0R` / `TP2 <= 4.0R`, **True BE (`TP1 Hit + 50% Partial`)**.
- **SMT & Kotak Quarter**: `Pair (2 Aset)` (`FX:XAGUSD`) + **Kotak Quarter Horizontal (`Q1–Q4`)** di bawah chart + garis horizontal **`PQ H / PQ L`** untuk verifikasi visual SSMT (`90m` / `6H` / `1H` / `4H`).
- **Kill Zones (NY)**: Asia (`20:00–00:00`), London (`02:00–05:00`), NY AM (`07:00–10:00`), London Close (`10:00–12:00`), Silver Bullet `Ikuti KZ Aktif`, `NY PM` OFF.
- **Friction Strategy**: `0.003%` komisi + `20` ticks slippage.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs xauusd && python3 scripts/lint_pine.py
```
