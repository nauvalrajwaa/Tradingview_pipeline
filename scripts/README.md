# `scripts/` — Build, Static Lint & Backtest Analytics Pipeline

Utilitas Python untuk membangun bundle siap copy-paste ke TradingView dari 1 sumber kanonik (`core/`) dan menganalisis ekspor `.xlsx` multi-chunk Strategy Tester:

- **`build_pairs.py`**: Menggabungkan `core/compass_map.pine` (`indicator()`), `core/trigger_position.pine` (`indicator()`), dan `core/backtest_lite.pine` (`strategy()`) dengan `pairs/<pair>/preset.yaml`, memvalidasi kecocokan 100% kunci `@preset:`, dan menulis 6 bundle siap paste (`01_compass`, `02_trigger`, `03_backtest`) di `pairs/xauusd/` & `pairs/nasdaq/`.
- **`lint_pine.py`**: Linter statis Pine Script v6 (cek `//@version=6`, `request.security()`, `lookahead_on`, blok `ta.*`/`timeframe.change()`, `nz(bool/string)`, `shorttitle <= 10`, mutasi skalar global ilegal, continuation indent kelipatan-4, `DecimalFormat`, NASDAQ CFD safety, dan paritas preset).
- **`analyze_backtest.py`**: Merger & analyzer kuantitatif zero-dependency untuk satu atau banyak file `.xlsx` TradingView Strategy Tester — menggabungkan potongan 1 tahun (auto-deduplikasi overlap), merekonstruksi trade per setup dari leg partial `TP1+TP2/BE/SL`, menghitung MFE/MAE, durasi holding, friction stress test (`1×`–`2×`), breakdown **3 Sesi / Rank / SMT / Narrative / Entry / R2**, dan simulasi sensitivitas `TP2 R-Cap`.

## Perintah

```bash
python3 scripts/build_pairs.py
python3 scripts/lint_pine.py
python3 scripts/analyze_backtest.py --input backtest/exports/xauusd/m5 --out backtest/reports/xauusd_m5_report.md
```
