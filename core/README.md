# `core/` — Single Source of Truth (Pine Script v6)

Folder ini menyimpan sumber kanonik ketiga skrip utama (100% valid Pine Script v6 standalone):

- `compass_map.pine` — **Funded Compass v3** (`indicator()`, `26` penanda `// @preset:<key>`, `5` `request.security()` non-repainting).
- `trigger_position.pine` — **Funded Trigger v6.2 Ultra-Fast** (`indicator()`, `48` penanda `// @preset:<key>`, `4–6` `request.security()` dinamis non-repainting, `calc_bars_count=2000`, `in_warm_win` gating, 5 UDT, Gatekeeper terpadu, True BE, & GxT Triad SMT).
- `backtest_lite.pine` — **Funded Backtest Strat v3** (`strategy()`, `47` penanda `// @preset:<key>`, `4–6` `request.security()` dinamis non-repainting, `calc_bars_count=0` full 10K Essential, Deferred Drawing + 4 mode anotasi lengkap, **shading & label 3 sesi `Asia`/`London`/`NY`**, opsi fleksibel `bias_inval_mode`/`bias_align_mode`/`sess_exp_scope`/`be_trigger_mode`/`tp1_qty_pct`/`max_fill_bars`, ekspor CSV Strategy Tester bertag diagnostik, & **Dashboard 17-baris** via `BacktestStats` UDT).

## Aturan Perubahan
1. Lakukan semua perubahan logika **hanya di `core/`** (jangan mengedit file hasil generate di `pairs/*/*.pine` secara manual).
2. Setelah mengedit `core/*.pine` atau `pairs/*/preset.yaml`, jalankan:
   ```bash
   python3 scripts/build_pairs.py && python3 scripts/lint_pine.py
   ```
