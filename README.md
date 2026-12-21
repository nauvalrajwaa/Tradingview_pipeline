# TradingView Pipeline — ICT + GxT Triad SMT (XAUUSD & NASDAQ)

Pipeline pengembangan indikator & strategi backtest **TradingView Pine Script v6** berbasis metode **ICT** + **GxT Triad SMT** yang dirancang khusus untuk:
- **Disiplin eksekusi berbasis aturan baku** (proteksi akun Funded; *position sizing* eksekusi live diatur di luar skrip),
- **Dua instrumen utama**: **XAUUSD (Gold)** dan **NASDAQ (`US100` / `NAS100` / `NQ`)**,
- **TradingView Free & Essential Ready** (2 slot live terpisah + 1 skrip `strategy()` khusus backtest penuh 10.000 bar Essential dengan ekspor CSV Strategy Tester).

## Arsitektur Indikator & Backtest Strategy

| Slot Chart | Skrip | Peran | Versi & Budget |
| :--- | :--- | :--- | :--- |
| **Slot 1 (Live)** | **Funded Compass (`1.Compass`)** | Gatekeeper harian (`AVOID`/`CAUTION`/`Off`), Kill Zones (`Asia`/`LDN`/`NY AM`/`LDN Close`/`NY PM`), Silver Bullet (`sb_scope` sinkron), ICT Macros, ADR, PO3 (`TDO` + `08:20`/`08:30`/`09:30` Open), `NWOG`/`NDOG`, HTF Bias (`D/4H/1H`), Seek & Destroy, ERL (`PWH/L`, `PDH/L`, Session H/L, `Prev RTH H/L`) | **v3** (`5/40` `request.security`, lane kanan `48+`) |
| **Slot 2 (Live)** | **Funded Trigger (`2.Trigger`)** | Gatekeeper terpadu (`Hard Block`/`Soft Warning`/`Off`), Multi-TF Bias (`1H`/`4H`/`4H+1H`/`D+4H`/`D+4H+1H`/`Custom`), HTF IRL FVG (`M15`/`H1`/`4H`/`Daily`) non-repainting, Sweep/Turtle Soup/IRL Tap, Anti-Run, `tCISD`/`iFVG`, Mandatory `MSS`, **GxT Triad SMT**, Entry (`FVG`/`tCISD Dulu`/`tCISD Saja`), `min_sl_atr`/`min_sl_pct` floors, Universal `max_tp1/2_rr` caps, True BE (`TP1`/`1:1R`/`Off`), Dynamic Webhook Alert (Telegram/JSON) | **v6.4** (`4–7/40` `request.security`, `calc_bars_count=0` full 10K Essential, lane kanan `6..40`) |
| **Backtest (`strategy()`)** | **Funded Backtest Strat (`3.Backtest`)** | Skrip **`strategy()`** khusus backtest & optimasi penuh dengan **anotasi lengkap**, **anotasi 3 sesi (`Asia`/`London`/`NY`)**, default **friction realistis**, opsi **`smt_feed_tf`** (`Chart`/`15m`/`30m`/`60m`), `M15` IRL, `min_sl_pct`, `tCISD Saja`, kontrol fleksibel bias/holding/BE, ekspor **XLSX/CSV Strategy Tester** bertag diagnostik, & **Dashboard 18-baris** (Rank + SMT + 3 Sesi + baris diagnostik `Bias / SMT Sync % / Cost`) | **v3.2 `strategy()`** (`4–7/40` `request.security`, `calc_bars_count=0` full 10K Essential, `500` lines/labels/boxes) |

## Struktur Repositori

```text
Tradingview_pipeline/
├── core/                         # Single Source of Truth (Pine v6 kanonik)
│   ├── compass_map.pine          # Funded Compass v3 (27 @preset keys)
│   ├── trigger_position.pine     # Funded Trigger v6.4 (53 @preset keys)
│   └── backtest_lite.pine        # Funded Backtest Strat v3.2 strategy() (52 @preset keys, 3-Sess + Diagnostik)
├── pairs/
│   ├── xauusd/                   # Pair 1: Gold (XAUUSD — Pair/Triad SMT, COMEX 08:20)
│   │   ├── README.md
│   │   ├── preset.yaml
│   │   ├── 01_compass_xauusd.pine   # Siap copy-paste (Slot 1 Live)
│   │   ├── 02_trigger_xauusd.pine   # Siap copy-paste (Slot 2 Live)
│   │   └── 03_backtest_xauusd.pine  # Siap copy-paste (Strategy Tester + Full Anotasi + 3 Sesi)
│   └── nasdaq/                   # Pair 2: NASDAQ (US100/NAS100 — Index KZ, GxT Triad SMT)
│       ├── README.md
│       ├── preset.yaml
│       ├── 01_compass_nasdaq.pine   # Siap copy-paste (Slot 1 Live)
│       ├── 02_trigger_nasdaq.pine   # Siap copy-paste (Slot 2 Live)
│       └── 03_backtest_nasdaq.pine  # Siap copy-paste (Strategy Tester + Full Anotasi + 3 Sesi)
├── backtest/
│   ├── README.md
│   ├── exports/                  # Multi-chunk .xlsx/.csv Strategy Tester (gitignored)
│   ├── reports/                  # Laporan evaluasi kuantitatif Markdown
│   └── strategy_mirror.pine      # Mirror strategy() ringan (legacy reference)
├── scripts/
│   ├── README.md
│   ├── analyze_backtest.py       # Analyzer multi-chunk XLSX/CSV tanpa dependensi
│   ├── build_pairs.py            # Build otomatis core/ + preset.yaml -> 6 pairs/*/*.pine
│   └── lint_pine.py              # Linter statis Pine v6 + cek konsistensi pair
├── docs/
│   ├── 01_trading_playbook.md    # SOP / "Cara Bermain" ICT
│   ├── 02_audit_and_evaluation.md# Audit awal v2/v5.3
│   ├── 03_xauusd_vs_nasdaq_guide.md # Panduan kalibrasi XAUUSD vs NASDAQ
│   ├── 04_revision_plan.md       # Rencana revisi R0–R4 (selesai diimplementasikan)
│   └── 05_script_options_and_annotations.md # Referensi lengkap 218 input, anotasi, panel & dashboard
└── manuals/                      # Manual pengguna per pair & skrip (Markdown + PDF siap cetak A4)
    ├── README.md
    ├── xauusd/{01_compass,02_trigger}/
    └── nasdaq/{01_compass,02_trigger}/
```

- **Manual Pengguna Pair-Spesifik (MD + PDF A4)**: [manuals/README.md](manuals/README.md) — panduan operasional, anotasi, panel live, & 100% opsi terkalibrasi terpisah untuk `XAUUSD` dan `NASDAQ` (`01_compass` & `02_trigger`).
- **Referensi Lengkap Opsi & Anotasi**: [docs/05_script_options_and_annotations.md](docs/05_script_options_and_annotations.md) — seluruh 218 input settings, anotasi chart, status lifecycle, panel live, & dashboard backtest.

## Cara Pakai di TradingView

### Mode Live Trading (2 Indikator)
1. Pilih folder pair Anda (`pairs/xauusd/` atau `pairs/nasdaq/`).
2. Copy-paste `01_compass_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 1, Panel Top Right).
3. Copy-paste `02_trigger_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 2, Panel Bottom Right).
4. Jika memakai broker selain `OANDA` (mis. `PEPPERSTONE` atau `CAPITALCOM`), ganti input simbol pembanding di UI TradingView atau ubah `pairs/<pair>/preset.yaml` lalu rebuild.

### Mode Backtest & Optimasi (`strategy()` — Essential 10.000 Bar + Ekspor XLSX/CSV)
1. Copy-paste **`03_backtest_<pair>.pine`** (`XAU.BT` / `NQ.BT`) ke TradingView Pine Editor → **Add to chart** → setiap kali upgrade versi, klik **Settings → Defaults → Reset settings**.
2. Di chart, Anda langsung melihat **shading & label 3 sesi (`ASIA` / `LDN` / `NY`)**, seluruh anotasi struktur ICT, serta **Dashboard Statistik 18-baris** (termasuk baris diagnostik **`Bias | SMT Sync % | Cost`** di baris paling bawah).
3. Uji opsi optimasi di tab *Inputs*:
   - **`Mode Alignment Bias HTF`**: `1H Only`, `4H Only`, `4H + 1H Aligned`, `D + 4H Aligned`, `D + 4H + 1H Aligned`, `Custom TF`.
   - **`Batal Limit saat Bias Berubah`**: `Mixed / Flip (Ketat)`, `Hard Flip Penuh`, `HTF Induk Saja (4H Flip)`, `Off (Tahan Setelah MSS)`.
   - **`Cakupan Batal Sesi Limit`** + **`max_fill_bars` (`0–500`)**: uji holding/retest lebih lama antar-sesi.
   - **`Mode Trigger True BE`** + **`Persentase Partial Close TP1 (%)`**: bandingkan `TP1 + BE`, `1:1 R Early BE`, atau `Off (Hold Full ke TP2)`.
4. Buka tab **Strategy Tester → List of Trades → Export data (CSV)** — setiap baris sudah membawa komentar terstruktur (`BUY|S|NY-AM|SS|ERL->IRL|50CE|R1:2.0|R2:2.6`) untuk dianalisis & dioptimasi secara kuantitatif.

## Workflow Pengembangan Lokal (Pipeline)

```bash
# 1. Edit logika inti hanya di core/ atau ubah default parameter di pairs/<pair>/preset.yaml
# 2. Bangun ulang keenam bundle siap copy-paste:
python3 scripts/build_pairs.py

# 3. Jalankan linter statis Pine v6 & cek konsistensi XAUUSD/NASDAQ:
python3 scripts/lint_pine.py
```
