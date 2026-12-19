# `core/` — Single Source of Truth (Pine Script v6)

Folder ini menyimpan sumber kanonik ketiga indikator utama (100% valid Pine Script v6 standalone):

- `compass_map.pine` — **Funded Compass v3** (`26` penanda `// @preset:<key>`, `5` `request.security()` non-repainting).
- `trigger_position.pine` — **Funded Trigger v6.2 Ultra-Fast** (`48` penanda `// @preset:<key>`, `4–6` `request.security()` dinamis non-repainting, `calc_bars_count=2000`, `in_warm_win` gating, 5 UDT, Gatekeeper terpadu, True BE, & GxT Triad SMT).
- `backtest_lite.pine` — **Funded Backtest Full v2** (`47` penanda `// @preset:<key>`, `4–6` `request.security()` dinamis non-repainting, `calc_bars_count=3000`, Deferred Drawing + 4 mode anotasi lengkap termasuk `Full Packed (~80 Trade)` & `Full Classic (~42 Trade)`, sliding window `bt_offset_bars`, & Dashboard Statistik 14-baris via `BacktestStats` UDT).

## Aturan Perubahan
1. Lakukan semua perubahan logika **hanya di `core/`** (jangan mengedit file hasil generate di `pairs/*/*.pine` secara manual).
2. Setelah mengedit `core/*.pine` atau `pairs/*/preset.yaml`, jalankan:
   ```bash
   python3 scripts/build_pairs.py && python3 scripts/lint_pine.py
   ```
