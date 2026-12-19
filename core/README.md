# `core/` — Single Source of Truth (Pine Script v6)

Folder ini menyimpan sumber kanonik kedua indikator utama:

- `compass_map.pine` — **Funded Compass v2** (`549` baris, baseline asli belum diubah).
- `trigger_position.pine` — **Funded Trigger v5.3** (`2.374` baris, baseline asli belum diubah).

## Prinsip Pengembangan (Pipeline)

1. **Edit logika inti hanya di `core/`** agar perbaikan bug (mis. fix repainting, true Break-Even, anti-phantom SMT) tidak perlu disalin manual ke 4 file berbeda.
2. **Parameter spesifik pair** (Kill Zones, simbol SMT, ambang ADR, SL buffer, filter hari Jumat) didokumentasikan di `pairs/<pair>/preset.yaml`.
3. Pada fase P2 (`scripts/build_pairs.py`), file di `pairs/xauusd/*.pine` dan `pairs/nasdaq/*.pine` akan di-generate otomatis dari `core/*.pine` + `pairs/<pair>/preset.yaml` sehingga selalu siap copy-paste ke TradingView tanpa drift.
