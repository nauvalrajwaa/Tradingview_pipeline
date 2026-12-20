# Evaluasi Kuantitatif & Anti-Overfitting — XAUUSD M5 `v3.2` (`60m` SMT + Real Friction) vs `v3.1` (`4H+1H`, `5m` SMT)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Baru (`v3.2`)**: `5` chunk kontigu (`2026-03-16` → `2026-12-19`, **9,1 bulan**, **`N = 41`** setup, `0` duplikat, `0` open leg, `0` input drift) di `backtest/exports/xauusd/m5/v32_60m_smt/`
- **Dataset Pembanding (`v3.1`)**: `5` chunk overlap identik (`2026-03-16` → `2026-12-19`, **`N = 40`** setup) dari `backtest/exports/xauusd/m5/v31_4h1h/`
- **Konfigurasi Terverifikasi**: `FX:XAUUSD` M5 | `4H + 1H Aligned` | `Pair (2 Aset)` (`FX:XAGUSD`) | `smt_feed_tf = 60m` | `FVG Dulu` | `min_sl_atr = 0.6` | `min_sl_pct = 0.0` | **`Commission = 0.003%` + `Slippage = 20 ticks` (`$0.20`)**
- **Laporan Raw**: [xauusd_m5_v32_60m_smt_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_60m_smt_report.md)

---

## 1. Ringkasan Eksekutif & Rekonsiliasi Head-to-Head (`Mar 16 – Dec 19, 2026`)

| Metrik (`Mar 16 – Dec 19, 2026`) | `v3.1` (`5m` SMT, 0 Cost) | `v3.2` (`60m` SMT, Gross) | `v3.2` (`60m` SMT, **Real Cost ON**) | Delta Net (`v3.2 - v3.1`) |
| :--- | :---: | :---: | :---: | :---: |
| **Total Setup (`N`)** | `40` | `41` | **`41`** | `+1` |
| **Win Rate (TP1+ / TP2)** | `45.0%` (`18/40`) | `43.9%` (`18/41`) | **`43.9% / 31.7%`** | `-1.1%` |
| **Net Return (R)** | `+23.89R` | `+22.24R` | **`+20.04R`** (`$2,003.91`) | **`-3.85R`** (`-1.65R` SMT, `-2.20R` cost) |
| **Profit Factor** | `2.09` | `1.97` | **`1.82`** | `-0.27` |
| **Max Drawdown / Streak** | `-8.99R` / `9L` | `-7.99R` / `8L` | **`-8.56R` / `8L`** | `+0.43R` lebih dangkal |
| **Sign-Flip `p` / Boot 95% CI** | `p = 0.0539` `[+1.4, +47.8]` | `p = 0.0698` `[-0.6, +45.3]` | **`p = 0.1039` `[-3.0, +43.3]`** | NS (`N = 41` masih kecil) |

### Dekomposisi Tepat Selisih `-3.85R` (`v3.2 - v3.1`)
1. **38 Trade Identik (`Matched`)**: `v3.1 +21.96R` → `v3.2 +19.87R` (**`-2.09R`**, rata-rata `-0.055R/trade`, **100% murni friksi broker**, `0` perbedaan arah/entry/outcome).
2. **3 Trade Baru Hanya di `v3.2` (`+0.17R` net / `+0.28R` gross)**: ketiganya adalah setup `NO_NARR` yang dipromosikan `Rank B -> A` (`3/5 -> 4/5`) oleh SMT `60m` (`#14 +2.24R`, `#19 -1.06R`, `#24 -1.01R`).
3. **2 Trade Hilang dari `v3.1` (`-1.93R` dampak)**:
   - `2026-06-29 ASIA FVG50` (`-1.00R` terhindar → `+1.00R`).
   - `2026-12-18 15:55 LDN/SB tCISD` (**`+2.93R` hilang → `-2.93R`**): SMT `60m` mematikan siklus `90m` dan melewatkan SMT intra-jam sehingga setup turun `Rank A -> B` dan terblokir.

---

## 2. Audit Friksi Broker Realistis (`Commission 0.003%` + `Slippage 20 ticks`)

Terverifikasi tepat sampai toleransi `<= $0.02` pada 38 trade yang cocok:
- **Komisi (`0.006%` RT)**: total `$145.02` (`1.45R`), rata-rata `$3.54` (`0.035R/trade`).
- **Slippage (`20 ticks = $0.20`)**: diterapkan TradingView khusus pada **stop exit** (`SL` `42/42` leg, `BE` `5/5` leg; `$0.00` pada limit entry/TP1/TP2). Total `$75.14` (`0.75R`), rata-rata `$1.83` (`0.018R/trade`).
- **Total Biaya Riil**: **`$220.16` (`2.20R`)**, rata-rata **`$5.37` (`0.0537R/trade`)**.
- **Amplifikasi Friksi pada Micro-SL (`Normalized 1R = $100`)**:

| Bucket Jarak SL | N | Komisi | Slippage | Total Biaya Riil | Max Loss Aktual | Win Rate | Net R |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SL% < 0.10%` (`< $4.00`)** | **4** | `$8.18` | `$6.31` | **`$14.48` (`0.145R`)** | **`-1.18R` (`#6`, SL `$2.69`)** | **`0.0%` (`0/4`)** | **`-4.58R`** |
| **`SL% >= 0.10%` (`>= $4.00`)** | **37** | `$3.04` | `$1.35` | **`$4.38` (`0.044R`)** | `-1.10R` | **`48.6%` (`18/37`)** | **`+24.62R`** |

- **Uji Ketahanan Biaya**: Di **`1.5×`** biaya riil tetap **`+18.94R` (PF `1.75`)**; di **`2.0×`** tetap **`+17.84R` (PF `1.68`)**; bahkan di **`2.0×` + tambahan slippage limit entry `20t`** tetap **`+15.58R` (PF `1.57`)**.

---

## 3. Nilai Statistik Sebenarnya dari SMT `60m` (`C1–C5`)

| Split / Perbandingan | Grup A (`SMT Active` / `Rank S`) | Grup B (`No SMT` / `Rank A`) | Fisher `p` | MWU `p` | Perm `p` |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **SMT Active vs No SMT (`ALL`, `N=41`)** | `7/16` (`43.8%`, `+4.77R`, PF `1.49`) | `11/25` (`44.0%`, `+15.27R`, PF `2.03`) | `1.0000` | `0.4955` | `0.6046` |
| **SMT Active vs No SMT (`C1–C4`, sebelumnya blind)** | **`3/12` (`25.0%`, `-3.55R`, PF `0.63`)** | **`9/20` (`45.0%`, `+12.26R`, PF `2.05`)** | `0.4519` | `0.1554` | `0.1725` |
| **SMT Active vs No SMT (`C5`, `Oct 26 – Dec 19`)** | `4/4` (`100%`, `+8.33R`, PF `∞`) | `2/5` (`40.0%`, `+3.01R`, PF `1.96`) | `0.1667` | `0.3913` | `0.2198` |
| **Rank S vs Rank A (`ALL`)** | `1/4` (`25.0%`, `+0.33R`, PF `1.11`) | `17/37` (`45.9%`, `+19.71R`, PF `1.92`) | `0.6178` | `0.9475` | `0.7727` |
| **OOS (`C1`, `Mar–May`) vs IS (`C2–C5`, `May–Dec`)** | `2/12` (`16.7%`, `-4.69R`, PF `0.56`) | `16/29` (`55.2%`, `+24.73R`, PF `2.78`, `p=0.022`) | **`0.0378`** | `0.0688` | `0.0518` |

**Temuan Kunci SMT `60m`:**
1. Di uji tanpa bias (`C1–C4`, `Mar – Okt 24`), `9` trade yang naik label `NONE -> MANIP` berakhir **`2/9` (`-3.72R`)** dan `Rank S` di `C1–C4` **`0/3` (`-3.13R`)**. Keunggulan SMT hanya terjadi di `C5` (`4/4`).
2. Di `C5` (`Oct 26 – Dec 19`), perpindahan `5m -> 60m` memotong deteksi SMT separuh (`8/10 -> 4/9`), menurunkan `SS ✓ -> MANIP` (`Nov 17`), dan membuang winner `+2.93R` (`Dec 18`) karena `90m` SMT mati dan ada lag intra-jam hingga 55 menit.
3. **Catatan Kode**: `core/backtest_lite.pine:2265` menggabungkan `"MANIP/SMT"` menjadi `"MANIP"` di komentar CSV sehingga export `.xlsx` belum memisahkan `MANIP` murni dari `SMT` biasa (layak dipecah pada revisi minor berikutnya).

---

## 4. Sinyal Struktural Lintas Rezim di Dalam `v3.2`

1. **Micro-SL `SL% < 0.10%` (`< $4.00`) — Sinyal Terkuat & Konsisten 100%**:
   - `0/4` (`0%`, **`-4.58R`**, biaya `3.3×` normal, `3/4` stop dalam `0–1` bar) di `v3.2`, identik dengan **`0/9` (`0%`, `-9.00R`)** pada `v3.1` 14,6 bulan (`0/5` Sep–Mar, `0/1` C1, `0/3` IS).
   - `SL% >= 0.10%`: `18/37` (`48.6%`), **`+24.62R`**, **PF `2.24`**, **MWU `p = 0.0012`**, **Perm `p = 0.0339`**, **Sign-Flip `p = 0.0429`** (Boot 95% CI `[+2.8, +47.2]`).
2. **`tCISD` vs `FVG50`**:
   - `tCISD`: `14/27` (`51.9%`), **`+19.38R`** (`+0.72R/tr`, PF `2.41`, DD `-4.35R`, stop `0–3b` `22.2%`), menang di OOS (`-1.51R` vs `-3.18R`) & IS (`+20.89R` vs `+3.84R`).
   - `FVG50`: `4/14` (`28.6%`), **`+0.66R`** (`+0.05R/tr`, PF `1.06`, DD `-7.40R`, stop `0–3b` `35.7%`).
3. **Sesi & Simetri Arah**:
   - **Core (`LDN + LDN/SB + NY-AM`)**: `13/22` (`59.1%`), **`+21.06R`**, PF `3.20`, DD `-3.28R` vs **Non-Core (`ASIA + LDNC`)**: `5/19` (`26.3%`), **`-1.03R`**, PF `0.93`.
   - `4/5` loser dengan `MFE >= 1.0R` terjadi di **`ASIA`**.
   - **BUY vs SELL**: simetris sempurna (`41.2%` PF `1.80` vs `45.8%` PF `1.83`, Fisher `p = 1.000`).

---

## 5. Keputusan & Urutan Eksperimen Fase E3 Selanjutnya

1. **Jangan jadikan `smt_feed_tf = 60m` sebagai baseline utama Fase E3** — ia memangkas 3 chunk OOS (`Sep 2025 – Mar 2026`), mematikan `90m` SMT, menambah lag 55 menit, dan menurunkan gross R `-1.65R` vs `5m`. Kembali ke **`Chart TF (Default)` (`5m`, `Cost: ON`)** di seluruh **8 chunk (14,6 bulan)** agar seluruh periode OOS+IS tetap masuk.
2. **Eksperimen #1 (Prioritas Tertinggi)**: **`min_sl_pct = 0.10` + `min_sl_action = "Skip Setup"`** (Chart TF `5m`, `4H+1H`, `Cost: ON`, 8 chunk) — satu-satunya tuas yang lolos signifikansi statistik lintas rezim (`0/9` di `v3.1`, `0/4` di `v3.2`, `p = 0.0012` MWU), memangkas amplifikasi biaya `3.3×`, dan mempertahankan `90%` sampel.
3. **Eksperimen #2**: **`entry_prio = "tCISD / iFVG Dulu"`** *(atau `"tCISD / iFVG Saja"`)* di 8 chunk (`Chart TF 5m`, `Cost: ON`) untuk memvalidasi efek pemindahan/penghapusan `FVG50` pada slot yang terbuka di live TV.
4. **Eksperimen #3**: **Validasi lintas aset NASDAQ M5** (`pairs/nasdaq/03_backtest_nasdaq.pine` v3.2, GxT Triad 3-aset) untuk mendorong total sampel menuju **`N >= 150–200`** sebelum mengunci preset final (Fase E4).
