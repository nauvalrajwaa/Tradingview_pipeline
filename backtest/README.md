# `backtest/` — Multi-Chunk Strategy Tester Exports & Reports

Folder terstruktur untuk menampung hasil ekspor `.xlsx` TradingView Strategy Tester (dipecah menjadi beberapa potongan waktu di akun Essential) dan laporan analisis kuantitatif gabungannya:

```text
backtest/
├── README.md
├── strategy_mirror.pine          # Legacy lightweight strategy() reference
├── exports/                      # File .xlsx/.csv mentah (gitignored, lokal)
│   ├── README.md                 # Panduan penamaan & cara gabung chunk 1 tahun
│   ├── xauusd/{m3,m5,m15}/       # Potongan ekspor XAU.BT per timeframe
│   └── nasdaq/{m3,m5,m15}/       # Potongan ekspor NQ.BT per timeframe
└── reports/                      # Laporan analisis Markdown hasil scripts/analyze_backtest.py
    ├── xauusd_m5_report.md             # v3.0 Baseline (4H+1H, Mei–Des 2026, N=32)
    ├── xauusd_m5_v31_report.md         # v3.1 4H Only [shifted] (Okt 2025–Des 2026, N=162)
    ├── xauusd_m5_v31_evaluation.md     # Audit v3.1 4H Only vs v3.0 Baseline
    ├── xauusd_m5_v31_4h1h_report.md    # v3.1 4H+1H Bersih (Okt 2025–Des 2026, N=59)
    └── xauusd_m5_v31_4h1h_evaluation.md# Audit final OOS vs IS + rencana A/B M5
```

## Cara Menjalankan Analisis Multi-Chunk

```bash
# Gabungkan semua .xlsx di folder XAUUSD M5 (auto-sort & anti-duplikat) -> Markdown report
python3 scripts/analyze_backtest.py --input backtest/exports/xauusd/m5 --out backtest/reports/xauusd_m5_report.md

# Gabungkan semua .xlsx di folder NASDAQ M5
python3 scripts/analyze_backtest.py --input backtest/exports/nasdaq/m5 --out backtest/reports/nasdaq_m5_report.md
```
