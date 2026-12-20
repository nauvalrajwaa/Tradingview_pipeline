# Evaluasi Kuantitatif & Rekonsiliasi Apples-to-Apples — Fase E3 Exp 1 (`min_sl_pct = 0.10` + `Skip Setup`)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Exp 1 (`v32_exp1_minsl_skip`)**: `5` chunk kontigu (`2026-03-16` → `2026-12-19`, **9,1 bulan**, **`N = 39`** setup, `0` duplikat, `0` open leg) di `backtest/exports/xauusd/m5/v32_exp1_minsl_skip/`
- **Pembanding Utama**: `v32_60m_smt` (`N = 41`, `min_sl_pct = 0`, `Perluas SL`, `60m` SMT, `Cost: ON`) & `v31_4h1h` overlap (`N = 40`, `5m` SMT, `0` cost)
- **Laporan Raw**: [xauusd_m5_v32_exp1_minsl_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_exp1_minsl_report.md)

> [!IMPORTANT]
> **Isolasi Confound Chunk 5 (`Oct 26 – Dec 19`)**: Chunk 1–4 Exp 1 memakai `smt_feed_tf = 60m` (100% *pure single-lever A/B* melawan `v32_60m_smt`), sedangkan **Chunk 5 memakai `smt_feed_tf = Chart TF (Default)` (`5m`)**. Karena **0 trade di Chunk 5** memiliki `SL% < 0.10%` (minimum `0.145%`), seluruh selisih di Chunk 5 (`+2.90R`, `2026-12-18 15:55`) adalah efek restorasi SMT `5m`, bukan `min_sl_pct`. Seluruh tabel di bawah memisahkan angka **RAW (`N=39`)** dan **Pure Normalized `60m` (`N=38`)**.

---

## 1. Rekonsiliasi Trade-by-Trade Tepat (`Exp 1` vs `v32_60m_smt`)

| Komponen Perubahan | Jumlah Trade | Dampak Net R | Keterangan |
| :--- | :---: | :---: | :--- |
| **Baseline `v32_60m_smt`** | `41` | **`+20.04R`** | `C1–C4: +8.70R`, `C5: +11.34R` |
| **Eliminasi Micro-SL `< 0.10%`** (C1–C4) | `-4` | **`+4.58R`** | 4/4 `SL` (`0%` WR): `04-16 -1.18R` (`$2.69`, 1b), `07-02 -1.11R` (`$3.82`, 1b), `10-08 -1.12R` (`$3.73`, 0b), `10-12 -1.16R` (`$2.78`, 6b) |
| **Trade Terbuka oleh `Skip Setup`** (C2) | `+1` | **`-1.04R`** | `2026-06-29 08:10 BUY ASIA FVG50` (`SL $10.75`, MFE `1.67R`, 52b) — tidak lagi tertimpa limit `<0.10%` yang di-skip |
| **37 Trade Identik (`Matched`)** | `37` | **`+0.00R`** | `0.0000R` selisih — `Skip Setup` tidak mengganggu 1 pun trade dengan `SL >= 0.10%` |
| **= Efek Murni `min_sl_pct=0.10 + Skip Setup` (`NORM-60m`)** | **`38`** | **`+23.58R`** (**`+3.54R`**) | Murni 1 tuas (lebih realistis `-1.04R` daripada simulasi offline `+24.62R`) |
| **Restorasi `Chart TF` SMT di C5** (`12-18 15:55`) | `+1` | **`+2.90R`** | `SELL LDN/SB tCISD TP1+TP2` (kembali muncul saat `90m`/5m SMT aktif) |
| **= Total Exp 1 RAW** | **`39`** | **`+26.48R`** (**`+6.44R`**) | PF `2.26`, MaxDD `-7.38R`, Max Streak `7` |

---

## 2. Dampak Friksi & Uji Statistik (`seed=42`, 10.000 Resample)

### Pemotongan Ekor Biaya Broker (`Commission 0.003%` + `Slippage 20t`)
- **Total biaya**: `$220.16 (2.20R)` → **`$169.56 (1.70R)`** (`NORM-60m: $166.34 = 1.66R`).
- **Biaya rata-rata/trade**: `$5.37` → **`$4.35`** (`-19%`).
- **Biaya maksimum 1 trade**: **`$18.18 → $9.34` (`-49%`)**; loss terburuk **`-1.18R → -1.09R`** — ekor amplifikasi biaya `3.30×` hilang 100%.

### Performa & Stress Biaya

| Slice / Skenario | N | WR (TP2%) | Net R (Avg) | PF | MaxDD / Strk | Sign-Flip `p` | Boot 95% CI | `0–3b` SL |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `v32_60m` ALL (`1.0×`) | 41 | `43.9%` (`31.7%`) | `+20.04R` (`+0.49`) | `1.82` | `-8.56R / 8` | `0.1029` | `[-3.22, +43.82]` | `26.8%` |
| `v32_60m` `C1–C4` (pure A/B) | 32 | `37.5%` (`28.1%`) | `+8.70R` (`+0.27`) | `1.41` | `-8.56R / 8` | `0.4059` | `[-10.69, +28.98]` | `31.2%` |
| **`Exp 1` `C1–C4` (pure A/B)** | **29** | **`41.4%`** (`31.0%`) | **`+12.24R`** (`+0.42`) | **`1.69`** | **`-7.38R / 7`** | `0.2374` | `[-7.17, +32.37]` | **`24.1%`** |
| **`Exp 1` NORM-60m (`1.0×`)** | **38** | **`47.4%`** (`34.2%`) | **`+23.58R`** (`+0.62`) | **`2.12`** | **`-7.38R / 7`** | **`0.0501`** | **`[+1.50, +46.24]`** | **`21.1%`** |
| `Exp 1` NORM-60m `2.0×` | 38 | — | `+21.92R` (`+0.58`) | `2.00` | `-7.77R / 7` | `0.0694` | `[-0.22, +44.71]` | — |
| **`Exp 1` RAW (`1.0×`)** | **39** | **`48.7%`** (`35.9%`) | **`+26.48R`** (`+0.68`) | **`2.26`** | **`-7.38R / 7`** | **`0.0327`** | **`[+3.71, +49.37]`** | **`20.5%`** |
| `Exp 1` RAW OOS (`C1`) | 11 | `18.2%` (`18.2%`) | `-3.50R` (`-0.32`) | `0.63` | `-6.34R / 6` | `0.4818` | `[-11.64, +8.49]` | `54.5%` |
| `Exp 1` RAW IS (`C2–C5`) | 28 | `60.7%` (`42.9%`) | `+29.98R` (`+1.07`) | `3.61` | `-2.13R / 2` | `0.0073` | `[+10.49, +48.95]` | `7.1%` |
| `Exp 1` RAW `2.0×` | 39 | — | `+24.78R` (`+0.64`) | `2.13` | `-7.77R / 7` | **`0.0447`** | `[+1.89, +47.77]` | — |
| `Exp 1` RAW `2.0× + 1× ES20t` | 39 | — | `+23.86R` (`+0.61`) | `2.06` | `-7.93R / 7` | `0.0529` | `[+1.00, +46.89]` | — |

---

## 3. Sinyal Fitur Tersisa & Guard Anti-Overfitting

1. **`tCISD` vs `FVG50` — Konsisten Menang di SEMUA 3 Rezim**:
   - Unseen OOS (`Sep 25 – Mar 26`, `v3.1`, `SL>=0.10%`): `tCISD` **`+2.38R`** vs `FVG50` **`-1.18R`**.
   - `C1` OOS (`Mar–May 26`): `tCISD` **`-0.33R`** (`PF 0.95`, `37.5%` 0–3b) vs `FVG50` **`-3.18R`** (`0/3`, `100%` 0–3b).
   - `C2–C5` IS (`May–Dec 26`): `tCISD` **`+24.91R`** (`72.2% WR`, PF `5.81`) vs `FVG50` **`+5.07R`** (`40.0% WR`, PF `1.80`).
   - Total `Exp 1` RAW: `tCISD` **`+24.58R` (`57.7% WR`, PF `3.14`, DD `-3.16R`, `p=0.0173`)** vs `FVG50` `+1.89R` (`30.8%`, PF `1.20`, DD `-7.33R`).
2. **Peringatan Anti-Overfitting untuk `ASIA`**:
   - Di `C1–C5` (`Mar–Dec 26`), `ASIA` hanya `+0.30R` (`4/16`, `5/6` loser `MFE >= 1.0R`), sedangkan Core (`LDN+LDN/SB+NY-AM`) `+25.14R` (PF `3.99`).
   - **TAPI** pada 3 chunk OOS `Sep 25 – Mar 26` (`v3.1`, `SL>=0.10%`), `ASIA` justru **`3/8 (+2.97R)`** vs Non-ASIA **`1/6 (-1.76R)`**! **Jangan matikan `ASIA`** sebelum diuji penuh di 8 chunk + NASDAQ.
3. **Distribusi `SL%` (`0.10%–0.13%`)**: `2/5` (`40.0%`, `+1.22R`, PF `1.37`) — tidak ada jurang performa di atas `0.10%`; **jangan diperketat ke `0.13%`**.
4. **Simetri Arah**: `BUY` (`43.8%`, `+9.92R`, PF `2.05`) vs `SELL` (`52.2%`, `+16.56R`, PF `2.43`, Fisher `p=0.748`) — simetris.

---

## 4. Keputusan & Urutan Eksekusi Berikutnya

- **Verdict `min_sl_pct = 0.10` + `Skip Setup`**: **LULUS sebagai *structural friction/risk-hygiene baseline* untuk Fase E3** (`0/9` di 14,6m, potong max cost `-49%`, naikkan PF `1.82 → 2.12` murni tanpa merusak 1 pun winner), namun **belum dikunci permanen ke `preset.yaml`** sebelum lolos 8 chunk penuh + lintas aset NASDAQ.
- **Urutan Langkah Terbaik**:
  1. **Tutup baseline 8 chunk `Chart TF (5m)` (`min_sl_pct = 0.10` + `Skip Setup`, `4H+1H`, `Cost: ON`)**: Chunk 5 (`Okt 26 – Des 19`) sudah `Chart TF`, jadi cukup export **7 chunk mundur (`Sep 2025 – Okt 24, 2026`)** → menghasilkan baseline 14,6 bulan penuh (`N ≈ 50`) bebas bias `60m`.
  2. **Exp 2 (`entry_prio = "tCISD / iFVG Dulu"` atau `"Saja"`)** di atas `min_sl_pct = 0.10 + Skip Setup` (`Chart TF 5m`, `Cost: ON`, 8 chunk penuh).
  3. **Exp 3 — Validasi Lintas Aset NASDAQ M5** (`pairs/nasdaq/03_backtest_nasdaq.pine` v3.2, `Chart TF 5m`, `Cost: ON`) untuk mencapai **`N >= 150–200`** sebelum Fase E4 freeze preset.
