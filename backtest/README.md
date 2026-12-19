# `backtest/` — Rencana Validasi Kuantitatif (`strategy()` Mirror)

Saat ini `trigger_position.pine` memiliki `keep_hist` (*Mode Backtest visual*), tetapi terbatas oleh kuota gambar TradingView (`max_lines_count=500`, `max_labels_count=500`) sehingga riwayat visual mulai terhapus setelah ~20–26 setup.

## Rencana Pengembangan (Fase P2)

1. Membuat mirror berbasis `strategy()` (terpisah dari indikator eksekusi live) yang menyalin logika inti `trigger_position` + gatekeeper `compass_map`.
2. Memodelkan biaya transaksi realistis (spread & komisi XAUUSD vs NAS100/US100), partial exit di `TP1`, serta **true Break-Even** (menggeser SL ke harga entry setelah `TP1`).
3. Menguji hipotesis strategi secara empiris (In-Sample & Out-of-Sample terpisah per pair):
   - Performa per Rank (`S` vs `A` vs `B` vs `C`),
   - Efektivitas trigger `ERL Sweep` vs `Int Sweep` vs `HTF IRL Tap`,
   - Dampak filter `Asia KZ`, `S&D Asia`, `ADR >= 85%`, dan `FVG outer edge` vs `50% CE / OTE`.
