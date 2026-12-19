# `scripts/` — Rencana Otomasi Build & Lint Pipeline

Folder ini disiapkan untuk utilitas Python lokal (Fase P2) yang menjembatani keterbatasan TradingView (setiap indikator harus 1 file utuh untuk di-paste ke Pine Editor) dengan prinsip *Single Source of Truth*:

- `build_pairs.py` *(planned)*: Membaca `core/compass_map.pine` & `core/trigger_position.pine` + `pairs/<pair>/preset.yaml`, menyuntikkan default parameter per pair (judul indikator, sesi Kill Zone, simbol SMT, ADR, buffer SL), dan menulis bundle siap pakai ke `pairs/xauusd/` dan `pairs/nasdaq/`.
- `lint_pine.py` *(planned)*: Pengecekan statis otomatis sebelum commit/paste ke TradingView:
  - Menghitung jumlah `request.security()` (batas TV: 40),
  - Memverifikasi pasangan `[1]` + `lookahead_on` agar bebas repainting/double-lag,
  - Memastikan tidak ada `sym_comp` XAGUSD yang bocor ke bundle NASDAQ,
  - Memeriksa konsistensi definisi sesi antara Compass dan Trigger.
