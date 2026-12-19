# `backtest/exports/` — Struktur Ekspor Multi-Chunk TradingView Essential

Karena akun TradingView **Essential** membatasi histori intraday per ekspor (`10.000` bar ≈ ~2 bulan di M5 / ~1 bulan di M3), ekspor backtest **1 tahun penuh** dipecah menjadi beberapa file `.xlsx` (atau `.csv`) lalu dimasukkan ke folder pair & timeframe masing-masing:

```text
backtest/exports/
├── xauusd/
│   ├── m3/       # Ekspor split M3 XAUUSD (per ~1 bulan / 10K bar)
│   ├── m5/       # Ekspor split M5 XAUUSD (per ~2 bulan / 10K bar)
│   └── m15/      # Ekspor split M15 XAUUSD (per ~6 bulan / 10K bar)
└── nasdaq/
    ├── m3/       # Ekspor split M3 NASDAQ
    ├── m5/       # Ekspor split M5 NASDAQ
    └── m15/      # Ekspor split M15 NASDAQ
```

## Konvensi Penamaan File (Disarankan)
Format bebas selama tetap `.xlsx` asli dari TradingView Strategy Tester, misalnya:
- `XAU.BT_FX_XAUUSD_2026-01_to_2026-02.xlsx`
- `XAU.BT_FX_XAUUSD_2026-03_to_2026-04.xlsx`
- ... atau nama bawaan TradingView (`XAU.BT_FX_XAUUSD_2026-12-20.xlsx`).

> **Auto-Merge & Anti-Duplikat**: Skrip `scripts/analyze_backtest.py` otomatis menggabungkan seluruh file `.xlsx` di satu folder, mengurutkan berdasarkan tanggal entri, dan membuang trade duplikat jika ada tanggal yang tumpang tindih (*overlap*) antar-potongan.

## Cara Menjalankan Analisis Gabungan

```bash
# Analisis XAUUSD M5 (menggabungkan semua .xlsx di folder tsb -> laporan di backtest/reports/)
python3 scripts/analyze_backtest.py --input backtest/exports/xauusd/m5 --out backtest/reports/xauusd_m5_report.md

# Analisis NASDAQ M5
python3 scripts/analyze_backtest.py --input backtest/exports/nasdaq/m5 --out backtest/reports/nasdaq_m5_report.md
```

> **Catatan Git**: File biner mentah `.xlsx`/`.csv` di dalam `backtest/exports/` di-ignore oleh `.gitignore` agar repositori tetap ringan; laporan hasil analisis Markdown di `backtest/reports/` tetap disimpan & di-track di Git.
