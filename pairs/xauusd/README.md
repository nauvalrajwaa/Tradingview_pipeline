# Pair 1 — XAUUSD (Gold)

Folder ini berisi 2 indikator untuk chart **XAUUSD** (Slot 1 & Slot 2 pada akun TradingView Free):

- `01_compass_xauusd.pine` — **Funded Compass** (Gatekeeper harian, Kill Zone, ADR, PO3/TDO, HTF Bias, ERL)
- `02_trigger_xauusd.pine` — **Funded Trigger** (HTF IRL FVG, Sweep/TS/IRL Tap, Anti-Run, tCISD/iFVG, MSS, SMT, Trade Plan)
- `preset.yaml` — Spesifikasi parameter baseline vs rekomendasi kalibrasi XAUUSD

## Status Saat Ini
Kedua file `.pine` masih **baseline asli (`v2` & `v5.3`)** yang belum diubah logikanya. Default skrip saat ini memang paling dekat dengan karakter **XAUUSD** (sesi Forex/Metal dan SMT default `OANDA:XAGUSD`).

## Checklist Pemasangan di Chart XAUUSD (TradingView Free)
1. Pilih feed broker utama Anda (mis. `OANDA:XAUUSD`, `FX:XAUUSD`, atau broker Funded yang sinkron dengan MT5 Anda).
2. Pasang `01_compass_xauusd.pine` (Panel di **Top Right**).
3. Pasang `02_trigger_xauusd.pine` (Panel di **Bottom Right**).
4. **Pastikan simbol SMT satu keluarga feed** dengan chart utama:
   - Chart `OANDA:XAUUSD` → SMT `OANDA:XAGUSD` (`inv_comp = false`, default).
   - Alternatif DXY (`TVC:DXY`, `inv_comp = true`): waspada gap sesi DXY yang bisa memicu phantom SMT (akan diproteksi di perbaikan P0).
5. Gunakan timeframe eksekusi **M5 atau M15** (wajib `<= M30` sesuai aturan `max_ltf_in`).

## Catatan Kalibrasi Utama XAUUSD (Untuk Fase P0–P1)
- **SL Buffer**: Default `sl_buf_ticks = 0` terlalu ketat untuk spread + wick Gold (`$0.15–$0.35`). Di fase P0 akan diganti buffer berbasis fraksi ATR / poin agar broker-agnostik (`0.01` vs `0.001` tick).
- **Seek & Destroy Asia**: `avoid_sd_asia = true` kadang terlalu agresif jika London hanya melakukan *Judas Swing* tipis ke dua sisi Asia range yang sempit; sebaiknya jadi `CAUTION` atau diberi filter lebar Asia range minimum.
- **Anchor Tambahan Gold**: Pertimbangkan marker **08:20 NY (COMEX Open)** dan **08:30 NY (US Macro News)** yang sangat sering menjadi titik sweep utama XAUUSD.
