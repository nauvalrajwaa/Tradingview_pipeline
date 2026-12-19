# `core/` — Single Source of Truth (Pine Script v6)

Folder ini menyimpan sumber kanonik kedua indikator utama (100% valid Pine Script v6 standalone):

- `compass_map.pine` — **Funded Compass v3** (`26` penanda `// @preset:<key>`, `5` `request.security()` non-repainting).
- `trigger_position.pine` — **Funded Trigger v6.0** (`48` penanda `// @preset:<key>`, `8` `request.security()` non-repainting, 5 UDT, Gatekeeper terpadu, True BE, & GxT Triad SMT).

## Aturan Perubahan
1. Lakukan semua perubahan logika **hanya di `core/`** (jangan mengedit file hasil generate di `pairs/*/*.pine` secara manual).
2. Setelah mengedit `core/*.pine` atau `pairs/*/preset.yaml`, jalankan:
   ```bash
   python3 scripts/build_pairs.py && python3 scripts/lint_pine.py
   ```
