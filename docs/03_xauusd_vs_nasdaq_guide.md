# Panduan Kalibrasi: XAUUSD vs NASDAQ (US100 / NAS100 / NQ)

Kedua instrumen sama-sama merespons konsep likuiditas ICT, tetapi memiliki **mikrostruktur sesi, pola volatilitas, korelasi SMT, dan skala tick yang berbeda jauh**. Menggunakan satu set parameter identik untuk keduanya akan membuat salah satu pair kehilangan banyak setup A+ atau justru terkena sinyal palsu.

---

## 1. Perbandingan Head-to-Head

| Dimensi | XAUUSD (Gold) | NASDAQ (`US100` / `NAS100` / `NQ`) | Status di Skrip Saat Ini |
| :--- | :--- | :--- | :--- |
| **Kill Zone Utama (NY Time)** | Asia (`20:00–00:00`), London (`02:00–05:00`), NY AM (`07:00–10:00`), LDN Close (`10:00–12:00`) | **NY AM Index (`08:30–11:00`)**, **NY PM (`13:30–16:00`)**, London (`02:00–05:00` opsional). Asia umumnya *chop* (hanya pembentuk range) | Hanya cocok untuk XAUUSD; NASDAQ tidak punya `08:30–11:00`, `13:30–16:00`, dan Asia masih memunculkan `TRADE OK` |
| **Anchor Waktu Kritis (PO3)** | `00:00 NY` (TDO), `08:20 NY` (COMEX Open), `08:30 NY` (US News) | `00:00 NY` (Midnight Open), `08:30 NY` (News/Pre-Open), **`09:30 NY` (US Equities Cash Open)**, ICT Macros (`09:50–10:10`, `13:50–14:10`, `15:15–15:45`) | Hanya ada `00:00 NY` (TDO) |
| **External Liquidity Tambahan** | `PWH/L`, `PDH/L`, `Asia/LDN/NY H/L` | Sama + **`Prev RTH H/L` (`09:30–16:00`)** & **Opening Gaps (`NWOG`/`NDOG`)** | Belum ada `Prev RTH H/L` & `NWOG`/`NDOG` |
| **Simbol SMT (TradingView Free Safe!)** | `OANDA:XAGUSD` (`inv_comp = false`) atau `TVC:DXY` (`inv_comp = true`, hati-hati gap sesi) | **Wajib peer CFD real-time** dari broker sejenis: `OANDA:SPX500USD`, `PEPPERSTONE:US500`, `CAPITALCOM:US500` (`inv_comp = false`). **Hindari `CME_MINI:ES1!`** pada akun Free (delay 10 menit!) | Hardcoded `OANDA:XAGUSD` → **salah total bila langsung dipasang di NASDAQ** |
| **Filter ADR (`adr_avoid_pct`)** | `85%` masuk akal untuk menghindari *exhaustion* Gold sore hari | Sering **terlalu ketat**: hari tren NQ sering menembus 85% ADR pada pagi hari lalu berlanjut kuat di NY PM (`13:30–16:00`). Idealnya `95–100%` atau mode `CAUTION` | Hardcoded default `85%` |
| **Filter `S&D Asia` (`avoid_sd_asia`)** | Cukup berguna, tetapi saat Asia sempit sering tersapu dua sisi oleh *Judas Swing* London sebelum tren bersih | Di NASDAQ, Asia range tipis sangat sering tersapu dua sisi sebelum `09:30 NY` — menyetel `AVOID` permanen bisa mematikan setup terbaik NY AM | Sama-sama `AVOID` keras (`true`) |
| **Filter Jumat Sore (`avoid_fri_pm`)** | `>= 11:00 NY` sangat bagus untuk Gold (likuiditas menipis pasca London Close) | Untuk NASDAQ, NY AM berlanjut hingga `11:00–12:00 NY`; cutoff lebih natural di `12:00 NY` (sebelum NY Lunch Jumat) | Hardcoded `>= 11:00 NY` |
| **Karakter Wick, Spread & SL Buffer** | Wick panjang (stop hunt agresif), spread `10–35¢`; tick berbeda antar broker (`0.01` vs `0.001`) | Spread `1–2.5` poin; tick berbeda (`0.25` futures vs `0.1`/`0.01` CFD). Lonjakan candle `09:30 NY` mendistorsi `ATR(14)` sementara | `sl_buf_ticks = 0` → rawan kena *spread stop-out* dan tidak portabel lintas broker |
| **Displacement & Anti-Run (`disp_atr_mult` / `run_atr_max`)** | `0.65×` / `1.20×` ATR cukup pas untuk ritme M5/M15 Gold | Saat `09:30–10:00 NY`, ekspansi NQ lebih impulsif; perlu kalibrasi empiris (`~0.70×` / `1.35×` ATR) di fase backtest | Sama-sama `0.65×` / `1.20×` |

---

## 2. Rekomendasi Pengaturan Immediate (Sebelum Kode P0–P1 Diterapkan)

Jika Anda langsung memakai baseline `v2` & `v5.3` hari ini di TradingView Free:

### Chart 1 — XAUUSD (`pairs/xauusd/`)
- Gunakan broker yang sama dengan akun Funded Anda (mis. `OANDA:XAUUSD`).
- `1.Compass`: Default sudah layak pakai; pertimbangkan geser `ext_erl_base` dari `30` ke **`45–50`** agar tidak menabrak label `2.Trigger`.
- `2.Trigger`:
  - `sym_comp`: `OANDA:XAGUSD` (pastikan broker sejenis dengan chart XAUUSD).
  - `sl_buf_ticks`: Tambahkan buffer manual sesuai `mintick` broker Anda (mis. `20–30` ticks jika `mintick = 0.01` → `$0.20–$0.30`).

### Chart 2 — NASDAQ (`pairs/nasdaq/`)
- Gunakan CFD real-time (mis. `OANDA:NAS100USD` / `PEPPERSTONE:NAS100` / `CAPITALCOM:US100`) agar sinkron dengan akun Free.
- `1.Compass`:
  - `en_asia_kz`: **`false`** (Asia tetap terekam jika butuh level, atau hanya pantau London/NY).
  - `sess_ny`: ubah ke **`0830-1100`**.
  - `adr_avoid_pct`: naikkan ke **`100.0`**.
  - `ext_erl_base`: **`45–50`**.
- `2.Trigger`:
  - **WAJIB** ubah `sym_comp` ke CFD S&P 500 broker yang sama (mis. `OANDA:SPX500USD` / `PEPPERSTONE:US500`, `inv_comp = false`).
  - `sl_buf_ticks`: Sesuaikan dengan `mintick` broker Anda agar minimal menutup spread `1.5–2.5` poin.
  - Catatan keterbatasan sementara: `2.Trigger` baseline masih meng-hardcode sesi NY `"0700-1000"` secara internal untuk deteksi sweep `NY H/L`; ini akan diselesaikan pada fase P1.
