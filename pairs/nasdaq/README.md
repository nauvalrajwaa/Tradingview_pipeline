# Pair 2 — NASDAQ (`US100` / `NAS100` / `NQ`)

Folder ini berisi 2 indikator untuk chart **NASDAQ** (Slot 1 & Slot 2 pada akun TradingView Free):

- `01_compass_nasdaq.pine` — **Funded Compass** (Gatekeeper harian, Kill Zone, ADR, PO3/TDO, HTF Bias, ERL)
- `02_trigger_nasdaq.pine` — **Funded Trigger** (HTF IRL FVG, Sweep/TS/IRL Tap, Anti-Run, tCISD/iFVG, MSS, SMT, Trade Plan)
- `preset.yaml` — Spesifikasi parameter baseline vs rekomendasi kalibrasi khusus Index NASDAQ

## Status & Peringatan Penting (Baseline v0)
Kedua file `.pine` masih **baseline asli (`v2` & `v5.3`)** dan **belum dikalibrasi untuk indeks saham AS**. Jika langsung dipakai sebelum fase P0–P1, perhatikan 3 penyesuaian manual wajib berikut di input TradingView:

1. **WAJIB GANTI `Simbol Korelasi SMT`** di `02_trigger_nasdaq.pine`:
   - Default skrip masih `OANDA:XAGUSD` (Perak/Gold peer) → **tidak valid untuk NASDAQ**.
   - Pada akun **TradingView Free**, **JANGAN** gunakan futures CME (`CME_MINI:ES1!`) jika chart utama Anda adalah CFD real-time (`OANDA:NAS100USD` / `PEPPERSTONE:NAS100` / `CAPITALCOM:US100`), karena data futures CME di akun Free mengalami **delay 10 menit** sehingga SMT menjadi rusak/palsu.
   - Gunakan pasangan CFD dari broker yang sama, misalnya:
     - Chart `OANDA:NAS100USD` → SMT `OANDA:SPX500USD` (`inv_comp = false`)
     - Chart `PEPPERSTONE:NAS100` → SMT `PEPPERSTONE:US500` (`inv_comp = false`)
     - Chart `CAPITALCOM:US100` → SMT `CAPITALCOM:US500` (`inv_comp = false`)
2. **Sesi Kill Zone Index**:
   - Ubah `Jam NY AM KZ (NY)` dari `0700-1000` ke **`0830-1100`** (mencakup rilis berita 08:30, **09:30 NY Equity Open**, dan AM Silver Bullet 10:00–11:00).
   - Pertimbangkan mematikan `Aktifkan Asia KZ` (`false`) untuk eksekusi, karena NASDAQ di sesi Asia cenderung *chop* dan hanya berguna sebagai pembentuk Asia Range / Liquidity.
   - Catatan: `02_trigger_nasdaq.pine` saat ini masih meng-hardcode sesi `"0700-1000"` secara internal; sinkronisasi input sesi masuk prioritas P1.
3. **ADR & NY PM Session**:
   - Pada hari tren indeks, NASDAQ sering menembus `85% ADR` sejak sesi pagi namun tetap tren kuat di **NY PM (`13:30–16:00 NY`)**. Pertimbangkan melonggarkan `adr_avoid_pct` ke `95–100%` pada indeks dan menambahkan tracking **NY PM KZ** + **09:30 NY Open** di fase P1.
