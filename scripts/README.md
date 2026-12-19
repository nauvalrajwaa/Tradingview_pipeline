# `scripts/` — Build & Static Lint Pipeline

Utilitas Python untuk membangun bundle siap copy-paste ke TradingView dari 1 sumber kanonik (`core/`) tanpa drift antar-pair:

- **`build_pairs.py`**: Menggabungkan `core/compass_map.pine` (`indicator()`), `core/trigger_position.pine` (`indicator()`), dan `core/backtest_lite.pine` (`strategy()`) dengan `pairs/<pair>/preset.yaml`, memvalidasi kecocokan 100% kunci `@preset:`, dan menulis 6 bundle siap paste (`01_compass`, `02_trigger`, `03_backtest`) di `pairs/xauusd/` & `pairs/nasdaq/`.
- **`lint_pine.py`**: Linter statis Pine Script v6 yang memverifikasi:
  - Baris 1 = `//@version=6`, delimiter seimbang, dan trailing newline,
  - Jumlah `request.security()` <= `40` dan bebas `lookahead_off` pada helper HTF bias/IRL (`f_htf_bias`, `f_htf_irl_fvg`, `f_htf_bias_and_irl`, `f_daily_bundle`, `f_htf_daily_bundle`),
  - Tidak ada `ta.*` / `timeframe.change()` di dalam blok kondisional/loop dan tidak ada `request.security()` di dalam loop/helper (mengizinkan guard `if` top-level dinamis Pine v6),
  - Tidak ada `nz(..., bool)` (`CE10123`), tidak ada `nz(..., string)`, tidak ada `shorttitle > 10` karakter, tidak ada mutasi variabel skalar global ilegal di dalam fungsi/method, tidak ada kelipatan-4 continuation indent di luar `()`, dan format `str.tostring()` sesuai `DecimalFormat`,
  - Tidak ada `XAGUSD` atau futures delay `CME_MINI:` di bundle NASDAQ,
  - Kesamaan penuh input sesi & gatekeeper antara Compass, Trigger, Backtest Strategy, dan `preset.yaml`.

## Perintah

```bash
python3 scripts/build_pairs.py
python3 scripts/lint_pine.py
```
