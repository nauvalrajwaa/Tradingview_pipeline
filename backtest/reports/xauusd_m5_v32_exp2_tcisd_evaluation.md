# Evaluasi Kuantitatif & Anti-Overfitting — Fase E3 Exp 2 (`tCISD / iFVG Dulu` + `min_sl_pct = 0.10` + `Skip Setup`)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Exp 2 (`v32_exp2_tcisd`)**: `7` chunk kontigu (**12,8 bulan**, `2025-11-24` → `2026-12-19`, **`N = 54`** setup, `0` duplikat, `0` open leg, **`0` drift** di seluruh 124 properti) di `backtest/exports/xauusd/m5/v32_exp2_tcisd/`
- **Konfigurasi**: `FX:XAUUSD` M5 | `4H + 1H Aligned` | `smt_feed_tf = 60m` | **`Prioritas Limit Entry = tCISD / iFVG Dulu`** | `min_sl_pct = 0.10` + `Skip Setup` | `Commission = 0.003%` + `Slippage = 20 ticks`
- **Laporan Raw**: [xauusd_m5_v32_exp2_tcisd_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_exp2_tcisd_report.md)

---

## 1. Verdict Utama: `tCISD / iFVG Dulu` GAGAL A/B vs `FVG Dulu` (`-7.21R`)

| Perbandingan Apples-to-Apples (`Cost: ON`, `min_sl_pct = 0.10`, `60m` SMT) | N | WR (TP2%) | Net R (Avg) | PF | MaxDD / Strk | `0–3b` SL | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Exp 1 NORM-60m` (`FVG Dulu`, `Mar 16 – Des 19`)** | **38** | **`47.4%`** (`34.2%`) | **`+23.58R`** (`+0.62`) | **`2.12`** | `-7.38R / 7` | `21.1%` | **`0.0500`** | **`[+1.50, +46.24]`** |
| **`Exp 2 C3–C7` (`tCISD Dulu`, `Mar 16 – Des 19`)** | **42** | `42.9%` (`28.6%`) | **`+16.37R`** (`+0.39`) | `1.65` | `-7.38R / 7` | `23.8%` | `0.1704` | `[-5.76, +39.54]` |
| *Selisih Murni (`Exp 2 - Exp 1 NORM-60m`)* | `+4` | `-4.5%` | **`-7.21R`** | `-0.47` | `0.00R` | `+2.7%` | **Melemah** | **CI jadi negatif** |

### Perbandingan 12,8 Bulan Penuh (`Nov 24, 2025 – Des 19, 2026`, `7` Chunk)

| Seri (`Nov 24, 2025 – Des 19, 2026`) | N | WR (TP2%) | Net R (Avg) | PF | MaxDD / Strk | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Exp 2` (`tCISD Dulu`, `1.0×` riil)** | **54** | `38.9%` (`25.9%`) | **`+14.57R`** (`+0.27`) | **`1.42`** | `-7.38R / 7` | `0.2688` (NS) | `[-9.85, +40.28]` |
| `Exp 2` OOS (`C1–C3`, Nov–Mei) | 24 | `25.0%` (`16.7%`) | **`-4.34R`** (`-0.18`) | `0.77` | `-6.34R / 6` | `0.5686` | `[-18.58, +12.08]` |
| `Exp 2` IS (`C4–C7`, Mei–Des) | 30 | `50.0%` (`33.3%`) | **`+18.91R`** (`+0.63`) | `2.20` | `-3.20R / 3` | `0.0736` | `[-0.06, +38.46]` |
| `v3.1` (`FVG Dulu`, 12,8m, est `1.0×` cost) | 54 | `40.7%` (`29.6%`) | **`+21.88R`** (`+0.41`) | **`1.64`** | `-9.59R / 9` | `0.1180` | `[-4.88, +49.40]` |
| `Exp 2` Stress **`2.0×` biaya riil** | 54 | — | `+11.97R` | `1.33` | `-7.77R / 7` | `0.3664` | `[-12.54, +37.82]` |

> **Konsentrasi Profit Ekstrem**: `>100%` profit 12,8 bulan `Exp 2` berasal dari **1 chunk tunggal (`C5 Jul–Agu: +15.03R`, `7/9`, PF `8.18`)**; ke-6 chunk lainnya jika digabung bernilai **`-0.46R`** (`45` trade).

---

## 2. Mengapa `tCISD / iFVG Dulu` Kalah Padahal `tCISD` Terlihat Unggul di `FVG Dulu`? (Jebakan *Selection Bias*)

Audit *trade-by-trade* (`Exp 1 NORM-60m` vs `Exp 2 C3–C7` + cek `C1–C2` vs `v3.1`) mengungkap 3 mekanisme pasti mengapa *offline filtering* bisa menipu jika tidak diuji live di TradingView:

1. **0 dari 11 Trade yang Berubah Membalikkan Hasil (`+0.33R` total)**:
   - Dari `11` trade cocok yang berpindah dari `FVG50 -> tCISD / iFVG`, **tidak satu pun loser berubah jadi winner** — hasilnya identik (`SL` tetap `SL`, `TP2` tetap `TP2`).
2. **Membangkitkan Kembali 3 Loser Micro-SL (`-3.26R`)**:
   - Karena titik entry `tCISD` lebih jauh dari SL daripada retest dalam `FVG50`, 3 loser `< 0.10%` yang sebelumnya berhasil diblokir oleh `min_sl_pct = 0.10 + Skip Setup` (`2025-12-19`, `2026-07-02`, `2026-10-12`) melebar melewati `0.10%` (`0.107%–0.149%`), lolos guard, dan **semuanya tetap kena SL (`-1.09R`, `-1.10R`, `-1.07R`)**!
3. **Menghilangkan 3 Winner Besar `FVG50` (`-9.98R`)**:
   - Tiga winner `TP1+TP2` besar dari `FVG50` — `2026-02-24` (`+3.30R`), `2026-11-04` (`+3.23R`), dan `2026-12-08` (`+3.45R`) — **hilang total** saat dipaksa memprioritaskan `tCISD`!
4. **Efek Samping Positif yang Terbukti**:
   - `FVG50` turun menjadi **`0/54`** (`52 tCISD + 2 iFVG`) → uji **`tCISD / iFVG Saja (Tanpa FVG)` tidak perlu dijalankan** karena hasilnya akan identik (`N = 54`).
   - Guard `min_sl_pct = 0.10` bekerja 100% bersih (`0/54` trade `< 0.10%` atau `< $4.00`; biaya rata-rata `$4.81 = 0.048R`, max `$10.23`, loss terburuk `-1.10R`).

---

## 3. Audit Internal 12,8 Bulan (`N = 54`) & Forensik OOS (`Nov 25 – Mei 26`)

- **SMT `60m` (aktif `C2–C7`, `N = 48`)**: `MANIP` (`6/15 = 40.0%`, `+1.62R`, PF `1.17`; OOS `0/4 -4.24R`) kembali tertinggal jauh dari `NONE` (`14/33 = 42.4%`, `+16.83R`, PF `1.84`). `Rank S` **`0/4` (`-4.17R`)** vs `Rank A` `21/50` (`+18.74R`).
- **Sesi (12,8m)**: `Core (30)` `+14.65R` (`46.7%`, PF `1.87`) vs `Non-Core (24)` `-0.08R` (`29.2%`, PF `1.00`, Fisher `p = 0.263` NS). `ASIA` tetap sedikit positif (`+1.01R`, `C1–C2 +1.41R`, `C4–C7 +3.11R`), `LDN/SB` minus di OOS & IS (`-2.18R`, `50%` `0–3b`), `LDNC*` `-1.09R` (`1/3`).
- **Simetri Arah**: `BUY` (`40.0%`, `+5.90R`, PF `1.47`) vs `SELL` (`38.2%`, `+8.67R`, PF `1.39`, Fisher `p = 1.000`) — simetris.
- **Forensik OOS (`Nov 25 – Mei 26`, `-4.34R`) vs IS (`Mei – Des 26`, `+18.91R`)**: OOS terjadi saat harga Gold ekstrem tinggi (`avg $4,670`, puncak `$5,187` vs `$4,127` IS) dengan whipsaw cepat (`median loser dur 4.0b` vs `14.0b`, `0–3b` stop `37.5%` vs `13.3%`, `SELL` menanggung `-6.36R` melawan reli parabolik). Baik `Core` (`-1.20R`) maupun `Non-Core` (`-3.15R`) rugi di OOS.

---

## 4. Keputusan Final XAUUSD M5 & Langkah Selanjutnya

1. **PERTAHANKAN `entry_prio = "FVG Dulu (ICT 2022)"`** — terbukti unggul **`+7.21R`** secara langsung melawan `tCISD / iFVG Dulu`, dan **lewati** uji `tCISD / iFVG Saja` (`0/54` FVG50).
2. **PERTAHANKAN `min_sl_pct = 0.10` + `Skip Setup`** sebagai *risk-hygiene floor* (`+3.54R` murni, `-49%` biaya maks), dan **kembalikan `smt_feed_tf = "Chart TF (Default)"`** (`60m` SMT sudah 2× terbukti melemahkan performa).
3. **BERHENTI mengutak-atik parameter XAUUSD sendirian (`N ≈ 50`)** — lebar Bootstrap 95% CI masih `~50R`; menambah filter lagi di 1 pair hanya akan menciptakan *curve-fitting*.
4. **Langkah Selanjutnya dengan ROI Tertinggi — Pindah ke Validasi Lintas Aset NASDAQ M5**:
   - Jalankan `pairs/nasdaq/03_backtest_nasdaq.pine` (**v3.2**, `OANDA:NAS100USD`, `Chart TF 5m`, `FVG Dulu`, `Cost: ON`, Triad 3-aset `NAS100 + SPX500 + US30` penuh) untuk mengejar sampel gabungan **`N >= 150–200`** di kelas aset yang independen.
   - *(Opsional cepat)* Jika ingin menutup 14,6 bulan XAUUSD bersih dulu, tinggal export 7 chunk `Sep 25 – Okt 24` dengan `FVG Dulu` + `min_sl_pct = 0.10 + Skip Setup` + `Chart TF (Default)` (C5 sudah ada).
