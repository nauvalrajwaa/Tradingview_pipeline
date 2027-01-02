# Pair 2 — NASDAQ (`US100` / `NAS100` / `NQ`)

Skrip siap copy-paste yang **dikalibrasi penuh untuk Indeks NASDAQ (`OANDA:NAS100USD`)**, dibangun otomatis dari `core/` + `pairs/nasdaq/preset.yaml` dan dipisahkan antara **Indikator** (alat bantu visual live, 0 sizing) dan **Strategi** (Strategy Tester / backtest):

## Struktur Folder
- `01_compass_nasdaq.pine` — `NQ.Comp` (**Slot 1 Live**: Funded Compass v3 — HTF Bias, Gatekeeper, ERL & PO3)
- `indicators/` (**Slot 2 Live — Pilih Single-TF atau MTF, nol position sizing**)
  - `indicators/01_trigger_single_nasdaq.pine` — `NQ.Trig` (Trigger Single-TF v6.5 + Kotak Quarter Horizontal + opsi Buffer Entry tCISD/iFVG)
  - `indicators/01_trigger_single_nasdaq_v66.pine` — `NQ.Tr66` (Trigger Single-TF v6.6 + Setup `#ID`, Smart TF Visibility, & GAP H1/H4 Permanen + 50% CE)
  - `indicators/02_trigger_mtf_nasdaq.pine` — `NQ.MTF.I` (Trigger MTF v1.0 `M15>M5>M3` + LTF Sweep Fallback + Kotak Quarter Horizontal + opsi Buffer Entry tCISD/iFVG)
  - `indicators/02_trigger_mtf_nasdaq_v11.pine` — `NQ.M11` (Trigger MTF v1.1 + Setup `#ID`, Smart TF Visibility, & GAP H1/H4 Permanen + 50% CE)
- `maps/` (**Pure ICT Chart Map / Annotator — Tanpa Sinyal BUY/SELL & Tanpa Order Plan ENTRY/SL/TP**)
  - `maps/01_ict_map_mtf_nasdaq_v10.pine` — `NQ.Map10` (ICT Map Annotator MTF v1.0: Filter Arah HTF, M15>M5>M3 Sweeps/tCISD/iFVG/MSS, GAP H1/H4 Permanen + 50% CE, GxT Triad SMT 4H/1H/90m/15m, Session ERL, & QBox)
  - `maps/02_ob_vp_map_nasdaq_v10.pine` — `NQ.OBVP` (ICT Order Block & Volume Profile Map v1.0: Strict ICT OB/Breaker + OB-Internal Volume Profile & OB-POC + Macro/Session VP VAH/POC/VAL/pPOC)
- `strategies/` (**Khusus Backtest & Ekspor `.xlsx` Strategy Tester**)
  - `strategies/01_backtest_single_nasdaq.pine` — `NQ.BT` (Backtest Single-TF v3.3 + Kotak Quarter Horizontal + opsi Buffer Entry tCISD/iFVG)
  - `strategies/02_backtest_mtf_nasdaq.pine` — `NQ.MTF` (Backtest MTF v1.1 `M15>M5>M3` + LTF Sweep Fallback + Kotak Quarter Horizontal + opsi Buffer Entry tCISD/iFVG)
- `preset.yaml` — Seluruh parameter default khusus NASDAQ

## Ringkasan Preset Default NASDAQ (CFD Real-Time Safe)
- **Kill Zones Index (NY)**: London (`02:00–05:00`), **NY AM Index (`08:30–11:00`)**, **NY PM Index (`13:30–16:00`)**, Silver Bullet (`03–04`, `10–11`, `14–15`), **ICT Macros** (`09:50`, `10:50`, `13:50`, `15:15`).
- **GxT Triad SMT (3 Aset CFD Real-Time)**: `OANDA:NAS100USD` + `OANDA:SPX500USD` + `OANDA:US30USD` (mendukung penuh `SSMT`, `Close Proximity`, `SMT Break`, `Strength Switch`) + **Kotak Quarter Horizontal (`Q1–Q4`)** & **`PQ H / PQ L`**.
- **Entry/SL/TP**: `Smooth ATR`, `FVG 50% CE`, opsi buffer entry `tCISD/iFVG` (default `Off` / `0.0` di NASDAQ hingga validasi baseline selesai), `SL Buffer = 0.12×ATR`, `Min SL = 0.6×ATR`, cap `TP1 <= 3.0R` / `TP2 <= 4.0R`, **True BE (`TP1 Hit + 50% Partial`)**.
- **Friction Strategy**: `0.002%` komisi + `10` ticks slippage.

## Rebuild Jika Mengubah `preset.yaml`
```bash
python3 scripts/build_pairs.py --pairs nasdaq && python3 scripts/lint_pine.py
```
