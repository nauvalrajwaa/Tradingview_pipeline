# Evaluasi Mendalam & Audit A/B — XAUUSD M5 v3.1 (`4H Only`, `N = 162`) vs v3.0 Baseline (`4H + 1H`, `N = 32`)

- **Periode Total**: `29 Sep 2025 – 19 Des 2026` (`14,6` bulan, `8` chunk kontinu, `324` leg tertutup = `162` setup unik; `1` leg `'Open'` di ujung chunk 5 `#39` dilewati bersih tanpa kontaminasi half-setup).
- **Laporan Raw Trade-by-Trade**: [`xauusd_m5_v31_report.md`](xauusd_m5_v31_report.md)
- **Laporan Baseline v3.0**: [`xauusd_m5_report.md`](xauusd_m5_report.md)

---

## 1. Temuan Paling Kritis: Pergeseran Input TradingView (`4H + 1H Aligned` → `4H Only`)

Saat kode strategi diperbarui ke **v3.1** di TradingView tanpa menekan **Reset Settings**, TradingView mempertahankan override input berdasarkan urutan posisi sehingga **2 parameter bergeser** dari preset default `pairs/xauusd/preset.yaml`:

| Parameter (`Properties`) | v3.0 Baseline (`N = 32`) | v3.1 Ekspor Baru (`N = 162`) | Efek |
| :--- | :---: | :---: | :--- |
| **`Mode Alignment Bias HTF`** | **`4H + 1H Aligned`** | **`4H Only`** | **Merusak edge**: menambah +61 trade kontra-1H yang merugi `-3.22R` raw (`-12.37R` @ 1,5× friction) |
| **`Aset Pembanding 1 (Comp1)`** | `OANDA:XAGUSD` | **`FX:XAGUSD`** | Positif (broker kini cocok dengan chart `FX:XAUUSD`) |
| **R5 (`min_sl_atr`, `max_tp1/2`, `sb_scope`)** | Nonaktif | `0.6 / 3R / 4R / Ikuti KZ` | Positif/netral pada trade yang cocok; menghapus `NY/SB` & micro-SL |
| **Commission / Slippage** | `0 / 0` | `0 / 0` | Masih belum memasukkan biaya realistis di Strategy Properties |

---

## 2. Uji Signifikansi & Stress Friction (`N = 162` vs `N = 32`)

| Dataset | N | TP1+ WR | TP2 WR | Net R (0×) | Avg R | PF | Max DD | Max Streak | Uji t vs 0R | Net R @ 1,0× / 1,5× / 2,0× |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **v3.0 Baseline (`4H+1H`, Mei–Des)** | 32 | **50,0%** | 31,2% | **+24,55R** | +0,77R | **2,54** | **-6,00R** | 6 | `t=+2,24, p=0,025` | `+21,35 / +19,75 / +18,15R` |
| **v3.1 ALL (`4H Only`, 14,6 bln)** | 162 | 30,9% | 22,8% | +21,13R | +0,13R | 1,19 | -19,93R | **20** | `t=+0,95, p=0,344` | `+4,93 / -3,17 / -11,27R` |
| — *Blind OOS (`Okt 25 – Mei 26`)* | 79 | 27,8% | 22,8% | +4,57R | +0,06R | 1,08 | -17,07R | 11 | — | `-3,33 / -7,28 / -11,23R` |
| — *In-Sample (`Mei – Des 26`)* | 83 | 33,7% | 22,9% | +16,56R | +0,20R | 1,30 | -11,95R | 12 | — | `+8,26 / +4,11 / -0,04R` |

> **Kesimpulan Statistik**: Di mode **`4H Only`**, `+21,13R` sepanjang 14,6 bulan **tidak signifikan secara statistik** (`p = 0,344`) dan **berbalik rugi** saat diberi friction realistis `1,5×` (`-3,17R`) hingga `2,0×` (`-11,27R`), dengan drawdown ekstrem **`-19,93R` (20 kekalahan beruntun pada 21 Apr – 17 Jun 2026)**.

---

## 3. Dekomposisi Overlap Head-to-Head (`11 Mei – 19 Des 2026`)

| Sub-Kelompok (`Mei–Des 2026`) | N | WR | TP2% | Net R | PF | Max DD | Net R @ 1,5× |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Matched `4H+1H` (v3.0)** | 22 | 50,0% (11/22) | 36,4% | `+19,62R` | 2,79 | -4,00R | `+16,32R` |
| **Matched `4H+1H` (v3.1 + R5)** | 22 | 50,0% (11/22) | **40,9%** | **`+19,78R`** | **2,80** | **-4,00R** | **`+16,48R`** |
| **Hanya di v3.0 (tereliminasi / tergeser)** | 10 | 50,0% (5/10) | 20,0% | `+4,94R` | 1,99 | -3,00R | `+3,44R` |
| **Tambahan Ekstra `4H Only` (Kontra-1H)** | **61** | **27,9% (17/61)** | **16,4%** | **`-3,22R`** | **0,93** | **`-14,37R`** | **`-12,37R`** |

- **Rekonsiliasi tepat**: `ΔMatched (+0,16R) - Only_v3.0 (+4,94R) + Extra_4H_Only (-3,22R) = -8,00R` (`+24,55R → +16,56R`).
- **Bukti R5 bekerja tepat sasaran**:
  - `v30 #29 → v31 #156`: diselamatkan dari `TP1+BE (+1,83R)` menjadi **`TP1+TP2 (+3,49R)`** (`+1,65R`) oleh `max_tp2_rr = 4,0R`.
  - `v30 #20` (`NY/SB 14:00 NY`, SL `\$2,19`, `-1,00R`): **tereliminasi total** oleh `sb_scope = Ikuti KZ Aktif` (`0` trade `NY/SB` di seluruh 162 setup!).
  - `v30 #11` (SL `\$0,27`, `-1,00R`) dan `#15` (SL `\$2,08`, `-1,00R`): **tereliminasi** oleh `min_sl_atr = 0,6`.
  - Sebaliknya, `5` winner v3.0 yang hilang (`#3`, `#6`, `#13`, `#24`, `#30`) sebagian besar **terhalang oleh posisi `4H Only` kontra-1H yang sedang terbuka** (`protect_active = true`) atau terpotong batas chunk `Jul 6`.

---

## 4. Evaluasi Faktor Struktural (OOS vs IS)

### A. Sesi (`Core` vs `Non-Core`)
- Pada **`Matched 4H+1H`**, **Core (`LDN + LDN/SB + NY-AM`) tetap unggul telak**: `8/12 (66,7% WR, +16,66R, PF 5,17)` vs `ASIA 3/9 (33,3%, +4,12R, PF 1,69)`.
- Tambahan trade **`4H Only`** justru menghancurkan Core (`8/30 = -4,21R`, khususnya `LDN 0/6 = -5,98R`).
- **`LDNC + LDNC/SB`** konsisten buruk di OOS maupun IS: **`1/9` (`11,1% WR`), `-4,64R`** (selaras v3.0 `-1,89R`) — kandidat terkuat untuk dimatikan (`en_ldnc_kz = false`) setelah dikonfirmasi ulang pada uji 8 chunk `4H + 1H`.

### B. Asimetri `BUY` vs `SELL` & Audit Simetri Kode Pine Script
- **`v3.1 ALL`**: `BUY` **`17/79 (21,5% WR, -18,41R, PF 0,70)`** vs `SELL` **`33/83 (39,8% WR, +39,53R, PF 1,79)`** (Fisher exact `p = 0,0169`, Welch `t = -2,63, p = 0,0085`).
- **Konsentrasi mengejutkan di `tCISD`**:
  - `FVG50`: `BUY 10/36 (27,8%, +0,53R)` vs `SELL 10/37 (27,0%, +0,69R)` (`p = 1,000` — **100% simetris!**).
  - `tCISD`: `BUY 7/41 (17,1%, -16,96R)` vs `SELL 21/43 (48,8%, +35,96R)` (**Fisher `p = 0,0026`** — terulang di OOS `2/13 vs 10/22` dan IS `5/28 vs 11/21`).
- **Audit Simetri Kode (`core/backtest_lite.pine`)**: **0 bug direksional ditemukan** (`f_htf_bias`, `f_htf_irl_step`, `f_check_int_sweep`, `f_capture/validate/process_pending`, `f_pick_limit_entry`, `f_calc_targets`, `f_open/sync_active_trade`, `down_run_open`/`up_run_open` seluruhnya 100% simetris secara aljabar dan non-repainting).
- **Penyebab struktural (rezim pasar + mekanisme `f_htf_bias`)**: Emas reli parabolik `\$3874 → \$5202` (`Okt 25 – Mar 26`) lalu **crash `-29,5%` (`-\$1533`) ke `\$3669` (`Mar – Des 26`)**. Karena `f_htf_bias()` memprioritaskan sweep wick 4H (`b_sw`/`s_sw`), mode `4H Only` terus menembak BUY saat pantulan wick kecil di tengah crash 9 bulan (Chunk 5: `15 BUY vs 4 SELL`, BUY `-10,48R`!).

### C. Ukuran SL, Instant Stop-Out, & Manajemen BE/TP
- `min_sl_atr = 0,6` memperbaiki paritas median SL `FVG50` (`\$8,70`) vs `tCISD` (`\$8,62`), namun pada volatilitas rendah M5 masih meloloskan `4` setup SL `< \$3,00` (`\$2,27–\$2,82`). Seluruh `5` trade `0-bar` SL punya SL `\$2,27–\$3,79`. Bucket SL `\$10–\$15` mencetak `+19,03R` (`38,5% WR`) vs `< \$10` mencetak `-6,71R`.
- **Stop-out instan (`0–3 bar`)**: `33,0%` (`37/112`) loser mati dalam `<= 15` menit; jauh lebih tinggi pada trade ekstra `4H Only` (`34,1%`) dibanding `Matched 4H+1H` (`18,2%`).
- **Early BE (`1:1 R`) tidak bisa disimpulkan dari Excel ringkasan**: meski `32/112` loser sempat menyentuh `MFE >= 1,0R`, `38/50` winner juga mengalami pullback `MAE <= -0,2R` (batas teoritis Net R `BE@1R` sangat lebar: `-79,7R` s.d. `+53,0R`). Wajib uji bar-by-bar langsung lewat input `be_trigger_mode` di TradingView.
- **SMT (Chunk 8 `26 Okt – 19 Des`, `N = 21`)**: `SMT != NONE` mencetak **`8/14 (57,1% WR, +12,91R, PF 3,16)`** vs `NONE` `3/7 (42,9%, +1,66R, PF 1,42)` — sangat menjanjikan namun belum signifikan secara statistik (`p = 0,659`) karena 7 chunk lama (`141` setup) tetap `0%` SMT akibat limit 10K bar Essential pada simbol sekunder.

---

## 5. Rencana Eksekusi Berikutnya (Uji Terkontrol R7)

1. **Wajib Reset & Ulangi 8 Chunk dengan `4H + 1H Aligned`** (JANGAN pakai `4H Only`):
   - Di TradingView: **Settings → Defaults → Reset settings** pada `03_backtest_xauusd.pine` (**v3.1**), pastikan:
     - `Mode Alignment Bias HTF = 4H + 1H Aligned`
     - `Aset Pembanding 1 (Comp1) = FX:XAGUSD` (sama broker dengan chart `FX:XAUUSD`, atau gunakan pasangan `OANDA:XAUUSD` + `OANDA:XAGUSD`)
     - *Strategy Properties*: `Commission = 0.003%`, `Slippage = 20` ticks.
   - Ekspor ulang 8 chunk ke `backtest/exports/xauusd/m5/v31_4h1h/` untuk mendapatkan benchmark **14,6 bulan `4H + 1H` + R5 yang bersih**!
2. **Setelah Benchmark `4H + 1H` 14,6 Bulan Tersedia**, uji satu per satu (A/B terkontrol):
   - Matikan `en_ldnc_kz = false` (kandidat terkuat berdasarkan `1/9` OOS+IS dan `1/4` v3.0).
   - Uji `min_sl_atr = 0,8–1,0` vs `0,6` (menekan stop-out instan `< \$4`).
   - Cek apakah asimetri `tCISD BUY vs SELL` (`p = 0,0026`) menghilang atau bertahan di bawah `4H + 1H Aligned`.
   - Uji bar-by-bar `be_trigger_mode = "1:1 R (Early BE)"` vs `"TP1 Hit"` serta `entry_prio = "tCISD / iFVG Dulu"` vs `"FVG Dulu"`.
