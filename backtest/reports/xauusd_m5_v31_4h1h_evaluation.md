# Evaluasi Final & Audit Anti-Overfitting — XAUUSD M5 v3.1 (`4H + 1H Aligned`, `N = 59`) vs v3.0 Baseline (`N = 32`)

- **Periode Total**: `29 Sep 2025 – 19 Des 2026` (`14,6` bulan kontinu, `8` chunk, `118` leg tertutup = **`59` setup unik**, `0` duplikat, `0` leg `'Open'`, `0` selisih input antar-chunk).
- **Konfigurasi Terverifikasi**: `Mode Alignment Bias HTF = 4H + 1H Aligned` | `Comp1 = FX:XAGUSD` (sama broker dengan `FX:XAUUSD`) | `min_sl_atr = 0.6` (`Perluas SL ke Min ATR`) | `max_tp1_rr = 3.0` | `max_tp2_rr = 4.0` | `sb_scope = Ikuti KZ Aktif` | `Commission = 0` | `Slippage = 0`.
- **Laporan Raw Trade-by-Trade**: [`xauusd_m5_v31_4h1h_report.md`](xauusd_m5_v31_4h1h_report.md)
- **Pembanding v3.0 Baseline (`Mei–Des 2026`)**: [`xauusd_m5_report.md`](xauusd_m5_report.md)
- **Pembanding v3.1 `4H Only` (`Okt 2025–Des 2026`)**: [`xauusd_m5_v31_evaluation.md`](xauusd_m5_v31_evaluation.md)

---

## 1. Perbandingan Head-to-Head R5 (`Mei–Des 2026`) + Blind OOS (`Okt 2025–Mei 2026`)

| Metrik | `v3.0` Baseline (`Mei–Des`, `N=32`) | **`v3.1` IS (`Mei–Des`, `N=28`)** | **`v3.1` OOS (`Okt 25–Mei 26`, `N=31`)** | **`v3.1` ALL (`14,6 bln`, `N=59`)** |
| :--- | :---: | :---: | :---: | :---: |
| **W / L (`TP1+ WR`)** | `16/16` (`50,0%`) | **`16/12` (`57,1%`)** | `6/25` (`19,4%`) | `22/37` (`37,3%`) |
| **Full `TP2`** | `10` (`31,2%`) | **`11` (`39,3%`)** | `5` (`16,1%`) | `16` (`27,1%`) |
| **Net R (`0×` Raw)** | `+24,55R` | **`+27,86R` (`+3,30R`)** | **`-7,76R`** | **`+20,10R`** |
| **Avg R / PF / Payoff** | `+0,77R / 2,54 / 2,54×` | **`+1,00R / 3,32 / 2,49×`** | `-0,25R / 0,69 / 2,87×` | `+0,34R / 1,54 / 2,60×` |
| **Max DD / Max Streak** | `-6,00R / 6` | **`-4,00R / 4`** | `-10,47R / 8` | `-10,47R / 9` |
| **Uji t vs `0R` (`2-sided p`)** | `+2,24 (p=0,033)` | **`+2,76 (p=0,010)`** | `-0,89 (p=0,383)` | `+1,43` (**`p=0,159`**) |
| **Realistic `1,0×` (`-0,10R`)** | `+21,35R` (`PF 2,21`) | **`+25,06R`** (`PF 2,90`, `p=0,019`) | `-10,86R` (`PF 0,60`) | `+14,20R` (`PF 1,35`, `p=0,318`) |
| **Stress `1,5×` (`-0,15R`)** | `+19,75R` (`PF 2,07`) | **`+23,66R`** (`PF 2,72`, `p=0,027`) | `-12,41R` (`PF 0,57`) | **`+11,25R`** (`PF 1,26`, `p=0,428`) |
| **Heavy `2,0×` (`-0,20R`)** | `+18,15R` (`PF 1,95`) | **`+22,26R`** (`PF 2,55`, `p=0,036`) | `-13,96R` (`PF 0,53`) | **`+8,30R`** (`PF 1,19`, `p=0,558`) |

### Rekonsiliasi Tepat Dampak R5 (`v3.0 N=32` → `v3.1 IS N=28`)
`+24,55R (v3.0) + 0,16R (27 cocok) + 2,14R (5 tereliminasi) + 1,00R (1 tambahan FX:XAGUSD) = +27,86R`
- **Cap `3R/4R` (`+0,16R` net pada 27 trade cocok)**: menyelamatkan `#29 → #56` (`TP1+BE +1,83R` → **`TP1+TP2 +3,49R`**, `+1,65R`), memangkas `#14 → #44` (`+4,88R → +3,49R`, `-1,40R`).
- **`sb_scope = Ikuti KZ Aktif` (`+1,00R`)**: mengeliminasi trade nyasar `#20` (`NY/SB 14:00 NY`, SL `\$2,19`, `-1,00R`); `0` trade `NY/SB` di seluruh `59` setup.
- **`min_sl_atr = 0,6` (`+0,14R` s.d. `+2,00R`)**: membuang micro-SL `#11` (`\$0,27`, `-1,00R`) dan `#15` (`\$2,08`, `-1,00R`), serta kemungkinan ikut membuang `#24` (`\$3,48`, `+1,86R`).
- **`FX:XAGUSD` vs `OANDA:XAGUSD` (`+1,00R`)**: menambah `#54` (`LDN/SB tCISD SS`, `+1,00R`).

---

## 2. Realitas Statistik 14,6 Bulan & Mengapa OOS (`#1–#31`) Berbeda Drastis dari IS (`#32–#59`)

- **Signifikansi penuh `N = 59`**: Bootstrap 10.000× CI 95% Net R = **`[-6,32R, +48,24R]`**, `P(Net <= 0) = 7,2%`, `p = 0,159` raw (`p = 0,428` di `1,5×` friction). **Secara statistik belum cukup kuat untuk dikunci/live penuh tanpa bukti sampel lebih besar.**
- **Perbedaan rezim OOS vs IS sangat nyata**: OOS `6/31 (19,4%, -7,76R)` vs IS `16/28 (57,1%, +27,86R)` (**Fisher `p = 0,0035`, Welch `p = 0,0088`**). Bahkan tanpa Chunk 8 yang memiliki SMT aktif, IS tanpa SMT (`#32–#49`, `9/18 = 50,0%, +13,21R`) tetap jauh melampaui OOS (`p = 0,051`).
- **Akar masalah OOS (`Okt 2025 – Mei 2026`)**:
  1. **Klaster 1 (`#1–#13`, `Okt 25 – Jan 26`, Emas reli `\$3874 → \$4829`)**: `1W/12L (-10,47R)` — `SELL 0/7 (-6,98R)` melawan reli parabolik, namun `BUY` juga kalah `1/6 (-3,49R)`; `5/13` trade punya SL `< \$5`.
  2. **Klaster 2 (`#25–#32`, `Apr – Mei 26`, whipsaw `\$4818 → \$4509`)**: `0W/8L (-7,99R)` — **`5/8 (62%)` mati dalam `0–3` bar (`<= 15` menit)**.
  3. **Lonjakan stop-out instan `0–3` bar di OOS**: **`12/31 (38,7%)`** trade OOS vs hanya **`3/28 (10,7%)`** trade IS (**Fisher `p = 0,0176`**).
  4. **Kebutaan SMT 10K Essential**: `0/49` trade di Chunk 1–7 (`Okt 25 – 24 Okt 26`) memiliki SMT aktif; **`73%` (`+14,64R / +20,10R`)** profit total terkonsentrasi di Chunk 8 (`26 Okt – 19 Des`, `7/10 = 70% WR`, `MANIP 5/7 = +11,67R`).

---

## 3. Evaluasi Ketat Setiap Dimensi Struktural (OOS vs IS)

| Dimensi | Blind OOS (`#1–#31`) | IS (`#32–#59`) | ALL (`N=59`) | Fisher / Welch `p` | Status Bukti |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Core (`LDN + LDN/SB + NY-AM`)** | `2/12 (16,7%)`, `-3,60R` | `12/16 (75,0%)`, `+24,62R` | **`14/28 (50,0%)`, `+21,02R` (`PF 2,51`)** | `p = 0,065` | Gagal pisah di OOS (`p=1,00`); jeda kering **68 hari** jika Non-Core dimatikan |
| **Non-Core (`ASIA + LDNC*`)** | `4/19 (21,1%)`, `-4,16R` | `4/12 (33,3%)`, `+3,23R` | `8/31 (25,8%)`, `-0,92R` (`1,5×: -5,57R`) | — | **`9/10` loser dengan `MFE >= 1,0R` terjadi di `ASIA`!** |
| **`tCISD`** | `4/18 (22,2%)`, `-1,59R` | `12/17 (70,6%)`, `+23,32R` | **`16/35 (45,7%)`, `+21,73R` (`PF 2,15`)** | `p = 0,170` | **Unggul di KEDUA rezim** (OOS `+4,58R`, IS `+18,78R` di atas `FVG50`) |
| **`FVG50`** | `2/13 (15,4%)`, `-6,17R` | `4/11 (36,4%)`, `+4,54R` | `6/24 (25,0%)`, `-1,63R` (`1,5×: -5,23R`) | — | Konsisten tertinggal; stop-out `0–3b` lebih tinggi (`33%` vs `20%`) |
| **`BUY` vs `SELL`** | `3/13 (-2,48R)` vs `3/18 (-5,28R)` | `5/11 (+7,58R)` vs `11/17 (+20,28R)` | `8/24 (+5,10R)` vs `14/35 (+15,00R)` | `p = 0,785` | **Simetris & sehat!** Krisis `tCISD BUY` (`p=0,0026`) **hilang total** (`p=1,000`) di `4H+1H` |
| **Micro-SL Cliff (`SL% < 0,10%`)** | **`0/6 (0%)`, `-6,00R`** | **`0/3 (0%)`, `-3,00R`** | **`0/9 (0%)`, `-9,00R`** vs `22/50 (+29,10R)` | `p = 0,020` raw *(~`0,12` Bonf)* | **Kandidat mekanis terbaik** untuk uji A/B `min_sl_atr = 0,8–1,0` |

---

## 4. Keputusan Anti-Overfitting & Rencana A/B Terkontrol Berikutnya

1. **Jangan kunci preset / jangan live penuh dulu** sampai sampel tervalidasi dengan **biaya realistis terpasang (`Commission = 0.003%`, `Slippage = 20` ticks)** dan **SMT aktif lintas rezim**.
2. **Hanya 3 uji A/B 1-variabel yang layak dijalankan pada benchmark `4H + 1H`**:
   - **Test A (`entry_prio = "tCISD / iFVG Dulu"`)**: kandidat paling konsisten lintas OOS & IS tanpa memangkas frekuensi se-ekstrem Core-only (harus diuji ulang di TradingView karena mengubah pilihan limit entry, bukan sekadar menghapus trade `FVG50`).
   - **Test B (`min_sl_atr = 0,8` dan `1,0`, bandingkan `Perluas SL` vs `Skip Setup`)**: menguji cliff `SL% < 0,10%` (`0/9` di OOS + IS) secara jujur memakai ATR bar aktual.
   - **Test C (`en_ldnc_kz = false` dulu; lalu terpisah bandingkan `en_asia_kz = false` vs `ASIA + be_trigger_mode = "1:1 R"`)**: karena `9/10` loser yang sempat mencapai `MFE >= 1,0R` terjadi di `ASIA`!
   - **Ditolak**: menurunkan `max_tp1_rr < 3,0` (merusak IS, batas atas total hanya `+0,25R–+2,00R`), dan menumpuk filter `Core + tCISD` sekaligus pada `N = 59` (`N = 20`, jeda kering 69 hari, berisiko tinggi *overfit*).
3. **Solusi Celah Data SMT & Sampel (`N >= 150–200`)**:
   - Uji **XAUUSD M15** (10.000 bar Essential ≈ **14–15 bulan dalam 1 chart penuh dengan SMT `FX:XAGUSD` aktif 100%!**) dan/atau kumpulkan ekspor **NASDAQ (`OANDA:NAS100USD`) M5** (`03_backtest_nasdaq.pine`) untuk validasi lintas aset.
