# `backtest/` — Mirror `strategy()` untuk Validasi Kuantitatif

- **`strategy_mirror.pine`**: Mirror non-repainting berbasis Pine Script v6 `strategy()` yang menyalin mesin sinyal `core/trigger_position.pine` v6.0 (Gatekeeper, Multi-TF Bias, ERL/Int/HTF-IRL trigger, Anti-Run, `tCISD`/`iFVG`, LTF MSS, **GxT Triad SMT**, 5-pilar scoring, Limit/Market entry, ATR SL buffer, `max_sl_atr`, Hybrid DOL+StdDev TP1/TP2, partial exit `50%` di TP1 + **True Break-Even** untuk sisa `50%` ke TP2, serta pembatalan limit saat Lunch/Rollover).

## Cara Pakai di TradingView Strategy Tester
1. Salin `backtest/strategy_mirror.pine` ke TradingView Pine Editor → **Add to chart** (hanya saat backtest, bukan di chart eksekusi live).
2. Sesuaikan input sesuai pair yang diuji (**XAUUSD** vs **NASDAQ**, termasuk `Mode Mesin SMT`, simbol `Comp1`/`Comp2` CFD real-time, sesi NY AM/PM, dan `Smooth ATR`).
3. Evaluasi **Net Profit, Profit Factor, Win Rate, Max Drawdown, dan Avg Trade** pada panel ringkasan & tab Strategy Tester untuk membandingkan performa antar-preset (`Rank S` vs `A`, `FVG Edge` vs `50% CE` vs `OTE`, `Strict Close Proximity` on/off).
