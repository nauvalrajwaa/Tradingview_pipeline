# `backtest/` — Legacy `strategy()` Reference

> **Catatan**: Sejak **Backtest Strat v3**, mesin `strategy()` utama dengan **full anotasi visual + 3 sesi (`Asia`/`London`/`NY`) + Dashboard 17-baris + CSV diagnostik** sudah terintegrasi langsung ke bundle pair otomatis:
> - **XAUUSD**: `pairs/xauusd/03_backtest_xauusd.pine` (`XAU.BT`)
> - **NASDAQ**: `pairs/nasdaq/03_backtest_nasdaq.pine` (`NQ.BT`)

- **`strategy_mirror.pine`**: Referensi `strategy()` ringan (tanpa visual anotasi struktur) berbasis mesin `core/trigger_position.pine` v6.0. Tetap dipertahankan sebagai pembanding ringan bila diperlukan.
