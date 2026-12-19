# `scripts/` — Build & Static Lint Pipeline

Utilitas Python untuk membangun bundle siap copy-paste ke TradingView dari 1 sumber kanonik (`core/`) tanpa drift antar-pair:

- **`build_pairs.py`**: Menggabungkan `core/compass_map.pine` & `core/trigger_position.pine` dengan `pairs/<pair>/preset.yaml`, memvalidasi kecocokan 100% kunci `@preset:`, dan menulis 4 bundle siap paste di `pairs/xauusd/` & `pairs/nasdaq/`.
- **`lint_pine.py`**: Linter statis Pine Script v6 yang memverifikasi:
  - Baris 1 = `//@version=6` dan trailing newline,
  - Jumlah `request.security()` <= `40`,
  - Tidak ada `lookahead_off` pada `f_htf_bias()` / `f_htf_irl_fvg()`,
  - Tidak ada `ta.*` / `request.security()` / `timeframe.change()` di dalam blok kondisional/loop,
  - Tidak ada `XAGUSD` atau futures delay `CME_MINI:` di bundle NASDAQ,
  - Kesamaan penuh input sesi & gatekeeper antara Compass, Trigger, dan `preset.yaml`.

## Perintah

```bash
python3 scripts/build_pairs.py
python3 scripts/lint_pine.py
```
