# TradingView Pipeline — ICT + GxT Triad SMT (XAUUSD & NASDAQ)

Pipeline pengembangan indikator **TradingView Pine Script v6** berbasis metode **ICT** + **GxT Triad SMT** yang dirancang khusus untuk:
- **Disiplin eksekusi berbasis aturan baku** (proteksi akun Funded; *position sizing* diatur di luar skrip),
- **Batasan akun TradingView Free** (**maksimal 2 indikator per chart** + bebas timeout 20 detik di M3/M5), dan
- **Dua instrumen utama**: **XAUUSD (Gold)** dan **NASDAQ (`US100` / `NAS100` / `NQ`)**.

## Arsitektur Indikator (TradingView Free Tier)

| Slot Chart | Indikator | Peran | Versi & Budget |
| :--- | :--- | :--- | :--- |
| **Slot 1 (Live)** | **Funded Compass (`1.Compass`)** | Gatekeeper harian (`AVOID`/`CAUTION`/`Off`), Kill Zones (`Asia`/`LDN`/`NY AM`/`LDN Close`/`NY PM`), Silver Bullet, ICT Macros, ADR, PO3 (`TDO` + `08:20`/`08:30`/`09:30` Open), `NWOG`/`NDOG`, HTF Bias (`D/4H/1H`), Seek & Destroy, ERL (`PWH/L`, `PDH/L`, Session H/L, `Prev RTH H/L`) | **v3** (`5/40` `request.security`, lane kanan `48+`) |
| **Slot 2 (Live)** | **Funded Trigger (`2.Trigger`)** | Gatekeeper terpadu (`Hard Block`/`Soft Warning`/`Off`), Multi-TF Bias (`1H`/`4H+1H`/`D+4H+1H`/`Custom`), HTF IRL FVG non-repainting, Sweep/Turtle Soup/IRL Tap, Anti-Run, `tCISD`/`iFVG`, Mandatory `MSS`, **GxT Triad SMT** (`SSMT` + `Close Proximity` + `SMT Break Reversal` + `Strength Switch / SS PSP`), Entry (`FVG Edge`/`50% CE`/`OTE 0.65`), ATR/Point SL Buffer, True Break-Even, Hybrid TP (`DOL + StdDev`) | **v6.2 Ultra-Fast** (`4–6/40` `request.security`, `calc_bars_count=2000`, `in_warm_win` gating, lane kanan `6..40`) |
| **Slot 2 (Backtest)** | **Funded Backtest Full (`3.Backtest`)** | Skrip khusus backtest visual dengan **100% logika & anotasi lengkap** (`Sweep/IRL`, `tCISD`, `iFVG`, `MSS`, `BUY/SELL [Rank]`, `IN ✓`, `ENTRY/SL/TP1/TP2`, `Outcome`, `SMT`) + **Deferred Drawing**, 4 mode anotasi (`Full Packed ~80 Trade`, `Full Classic ~42 Trade`, `Compact ~200 Trade`, `Stats Only`), sliding window (`bt_offset_bars`), & **Dashboard Statistik 14-baris** | **v2** (`4–6/40` `request.security`, `calc_bars_count=3000`, `500` lines/labels/boxes) |

## Struktur Repositori

```text
Tradingview_pipeline/
├── core/                         # Single Source of Truth (Pine v6 kanonik)
│   ├── compass_map.pine          # Funded Compass v3 (26 @preset keys)
│   ├── trigger_position.pine     # Funded Trigger v6.2 Ultra-Fast (48 @preset keys)
│   └── backtest_lite.pine        # Funded Backtest Full v2 (47 @preset keys, Full Annotations + Stats)
├── pairs/
│   ├── xauusd/                   # Pair 1: Gold (XAUUSD — Pair/Triad SMT, COMEX 08:20)
│   │   ├── README.md
│   │   ├── preset.yaml
│   │   ├── 01_compass_xauusd.pine   # Siap copy-paste (Slot 1 Live)
│   │   ├── 02_trigger_xauusd.pine   # Siap copy-paste (Slot 2 Live)
│   │   └── 03_backtest_xauusd.pine  # Siap copy-paste (Slot 2 Backtest Full Anotasi)
│   └── nasdaq/                   # Pair 2: NASDAQ (US100/NAS100 — Index KZ, GxT Triad SMT)
│       ├── README.md
│       ├── preset.yaml
│       ├── 01_compass_nasdaq.pine   # Siap copy-paste (Slot 1 Live)
│       ├── 02_trigger_nasdaq.pine   # Siap copy-paste (Slot 2 Live)
│       └── 03_backtest_nasdaq.pine  # Siap copy-paste (Slot 2 Backtest Full Anotasi)
├── backtest/
│   ├── README.md
│   └── strategy_mirror.pine      # Mirror strategy() untuk TradingView Strategy Tester
├── scripts/
│   ├── README.md
│   ├── build_pairs.py            # Build otomatis core/ + preset.yaml -> 6 pairs/*/*.pine
│   └── lint_pine.py              # Linter statis Pine v6 + cek konsistensi pair/Free-tier
└── docs/
    ├── 01_trading_playbook.md    # SOP / "Cara Bermain" ICT
    ├── 02_audit_and_evaluation.md# Audit awal v2/v5.3
    ├── 03_xauusd_vs_nasdaq_guide.md # Panduan kalibrasi XAUUSD vs NASDAQ
    └── 04_revision_plan.md       # Rencana revisi R0–R4 (selesai diimplementasikan)
```

## Cara Pakai di TradingView Free

### Mode Live Trading (2 Indikator)
1. Pilih folder pair Anda:
   - **Gold (XAUUSD)**: `pairs/xauusd/`
   - **NASDAQ (`US100`/`NAS100`)**: `pairs/nasdaq/`
2. Copy-paste `01_compass_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 1, Panel Top Right).
3. Copy-paste `02_trigger_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 2, Panel Bottom Right).
4. Jika Anda memakai broker selain `OANDA` (mis. `PEPPERSTONE` atau `CAPITALCOM`), ganti input simbol pembanding di UI TradingView atau ubah `pairs/<pair>/preset.yaml` lalu rebuild.

### Mode Backtest Visual Anotasi Lengkap (M3 / M5 — 1.500 hingga 3.000+ Candle)
1. Ganti sementara indikator Slot 2 dengan **`03_backtest_<pair>.pine`** (`XAU.BT` / `NQ.BT`).
2. Pilih **Mode Anotasi** sesuai kebutuhan di tab *Inputs*:
   - **`Full Packed (~80 Trade)`** *(Default)*: Semua anotasi struktur lengkap (`Sweep/IRL`, `tCISD`, `iFVG`, `MSS` + Risk/Reward Position Box + garis `TP1` + label `BUY/SELL + IN ✓` berisi hover tooltip harga Entry/SL/TP1/TP2 + `Outcome` + `SMT`) dengan ~2× kapasitas trade dibanding klasik.
   - **`Full Classic (~42 Trade)`**: Semua garis & label klasik persis `2.Trigger` (19 objek/trade, bebas churn untuk setup batal).
   - **`Compact (~200 Trade)`**: Risk/Reward Box + label Sinyal & Outcome (ringkas untuk histori panjang).
   - **`Stats Only (Tercepat)`**: Tanpa gambar trade; murni metrik Dashboard 14-baris hingga 3.000–5.000 bar.
3. Gunakan **`Offset Mundur (Bar)` (`bt_offset_bars`)** untuk menggeser jendela backtest ke masa lalu (mis. `0`, `1500`, `3000`) dan atur **"Calculated bars"** bawaan TradingView di tab *Inputs* bila ingin memperpanjang riwayat eksekusi.

## Workflow Pengembangan Lokal (Pipeline)

```bash
# 1. Edit logika inti hanya di core/ atau ubah default parameter di pairs/<pair>/preset.yaml
# 2. Bangun ulang keenam bundle siap copy-paste:
python3 scripts/build_pairs.py

# 3. Jalankan linter statis Pine v6 & cek konsistensi XAUUSD/NASDAQ:
python3 scripts/lint_pine.py
```
