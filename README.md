# TradingView Pipeline — ICT Rule-Based Indicators (XAUUSD & NASDAQ)

Pipeline pengembangan indikator **TradingView Pine Script v6** berbasis metode **ICT (Inner Circle Trader)** yang dirancang khusus untuk:
- **Disiplin eksekusi berbasis aturan baku** (proteksi akun Funded),
- **Batasan akun TradingView Free** (**maksimal 2 indikator per chart**), dan
- **Dua instrumen utama**: **XAUUSD (Gold)** dan **NASDAQ (`US100` / `NAS100` / `NQ`)**.

## Arsitektur 2-Indikator (TradingView Free Tier)

| Slot Chart | Indikator | Peran | Status Baseline |
| :--- | :--- | :--- | :--- |
| **Slot 1** | **Funded Compass (`1.Compass`)** | Gatekeeper harian (`AVOID`/`CAUTION`), Kill Zones, Silver Bullet, ADR, PO3 (TDO), HTF Bias (`D/4H/1H`), Seek & Destroy, External Liquidity (ERL) | `v2` (`549` baris, Pine v6) |
| **Slot 2** | **Funded Trigger (`2.Trigger`)** | Eksekusi LTF (`≤ M30`): HTF IRL FVG, Sweep/Turtle Soup/IRL Tap, Anti-Run, `tCISD`/`iFVG`, Mandatory `MSS`, SMT Divergence (`4H/1H/90m`), Scoring 5 Pilar (`Rank S/A/B/C`), Hybrid TP (`DOL + StdDev`), Trade Plan | `v5.3` (`2.374` baris, Pine v6) |

## Struktur Repositori

```text
Tradingview_pipeline/
├── core/                         # Single Source of Truth (kode Pine v6 inti)
│   ├── compass_map.pine          # Baseline Funded Compass v2
│   └── trigger_position.pine     # Baseline Funded Trigger v5.3
├── pairs/
│   ├── xauusd/                   # Pair 1: Gold (XAUUSD)
│   │   ├── README.md             # Panduan setup chart & kalibrasi XAUUSD
│   │   ├── preset.yaml           # Spesifikasi parameter XAUUSD (baseline & target)
│   │   ├── 01_compass_xauusd.pine
│   │   └── 02_trigger_xauusd.pine
│   └── nasdaq/                   # Pair 2: NASDAQ (US100 / NAS100 / NQ)
│       ├── README.md             # Panduan setup chart & kalibrasi NASDAQ
│       ├── preset.yaml           # Spesifikasi parameter NASDAQ (baseline & target)
│       ├── 01_compass_nasdaq.pine
│       └── 02_trigger_nasdaq.pine
├── docs/
│   ├── 01_trading_playbook.md    # Reverse-engineering SOP / "Cara Bermain" ICT dari kedua skrip
│   ├── 02_audit_and_evaluation.md# Audit teknis, repainting, logika, UX, & roadmap P0–P2
│   └── 03_xauusd_vs_nasdaq_guide.md # Perbandingan karakter XAUUSD vs NASDAQ & matriks kalibrasi
├── backtest/                     # Rencana mirror strategy() untuk validasi kuantitatif
├── scripts/                      # Rencana pipeline build/lint otomatis (core + preset -> pairs)
├── PROJECT.md                    # Ringkasan arsitektur & stack proyek
├── PROGRESS.md                   # Log progres & keputusan desain
└── TODO.md                       # Daftar tugas terprioritas
```

## Cara Pakai Saat Ini (Baseline)

1. Buka folder pair yang ingin dipasang:
   - Gold: `pairs/xauusd/`
   - NASDAQ: `pairs/nasdaq/`
2. Salin isi `01_compass_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 1).
3. Salin isi `02_trigger_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 2).
4. **Penting untuk NASDAQ (sebelum kalibrasi P1 diterapkan di kode):** ubah manual input `Simbol Korelasi SMT` dari `OANDA:XAGUSD` ke peer indeks real-time non-delayed (mis. `OANDA:SPX500USD` / `PEPPERSTONE:US500` sesuai broker CFD Anda — hindari futures `CME_MINI:ES1!` pada akun Free karena delay 10 menit). Lihat detail di [pairs/nasdaq/README.md](pairs/nasdaq/README.md).

## Dokumentasi Utama

- **Cara Bermain (Playbook ICT):** [docs/01_trading_playbook.md](docs/01_trading_playbook.md)
- **Audit & Evaluasi Menyeluruh + Roadmap:** [docs/02_audit_and_evaluation.md](docs/02_audit_and_evaluation.md)
- **Kalibrasi XAUUSD vs NASDAQ:** [docs/03_xauusd_vs_nasdaq_guide.md](docs/03_xauusd_vs_nasdaq_guide.md)
