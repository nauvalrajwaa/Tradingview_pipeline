# Evaluasi Produksi 18,3 Bulan — XAUUSD M5 Final Benchmark (`H1 IRL` + Pure ICT Swing SL, `0%` ATR)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Final (`v32_final_h1_pureswing`)**: `10` chunk kontigu (**18,3 bulan**, `2025-06-09` → `2026-12-19`, **`N = 61`** setup, `0` duplikat, `0` open leg, **`0` drift** di seluruh 124 properti) di `backtest/exports/xauusd/m5/v32_final_h1_pureswing/`
- **Konfigurasi Terkunci**: `FX:XAUUSD` M5 | `4H + 1H Aligned` | **`HTF IRL = H1`** | **`FVG Dulu (ICT 2022)`** | **Pure ICT Swing SL (`Points = 0.5`, `min_sl_atr = 0`, `min_sl_pct = 0.10`, `Skip Setup`)** | `Chart TF (Default)` (`5m`) | **`Commission = 0.003%` + `Slippage = 20 ticks`**
- **Laporan Raw**: [xauusd_m5_v32_final_h1_pureswing_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_final_h1_pureswing_report.md) *(catatan: tabel stress otomatis di file raw mengurangkan biaya flat di atas Net R yang sudah dipotong komisi/slippage; tabel stress bersih tanpa double-count ada di Bagian 2 di bawah)*

---

## 1. Audit 3 Periode (Termasuk Blind OOS Baru `Jun–Sep 2025`)

| Periode (`seed=42`, 10.000 resample) | N | WR (TP1+ / TP2) | Net R (Avg) | PF | MaxDD (`Ret/DD`, Strk) | `0–3b` SL | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C1–C2 Brand-New Blind OOS** (`Jun 9–Sep 27, 2025`) | `10` | `30.0% / 30.0%` | **`+0.55R`** (`+0.06`) | `1.07` | `-3.28R` (`0.17×`, `3L`) | `10.0%` | `0.9222` | `[-10.65, +11.92]` |
| **C3–C6 Prior OOS** (`Sep 29, 2025–Mei 9, 2026`) | `28` | `21.4% / 17.9%` | **`-5.75R`** (`-0.21`) | `0.75` | `-8.07R` (`-0.71×`, `7L`) | `32.1%` | `0.5344` | `[-21.14, +12.52]` |
| **C1–C6 Full OOS (`11,0 bln`, 0% SMT)** | `38` | `23.7% / 21.1%` | **`-5.20R`** (`-0.14`) | `0.83` | `-11.35R` (`-0.46×`, `10L`) | `26.3%` | `0.6248` | `[-24.41, +16.60]` |
| **C7–C10 IS (`7,3 bln`, `Mei 11–Des 19, 2026`)** | `23` | `60.9% / 47.8%` | **`+28.46R`** (`+1.24`) | **`4.03`** | `-2.12R` (`13.45×`, `2L`) | `4.3%` | **`0.0088`** | `[+9.88, +46.67]` |
| **FULL 18,3 BULAN (`C1–C10`, `1.0×` cost)** | **`61`** | **`37.7% / 31.1%`** | **`+23.26R`** (`+0.38`) | **`1.58`** | **`-11.35R`** (`2.05×`, `10L`) | `18.0%` | `0.1298` (NS) | `[-5.54, +52.82]` |

### Head-to-Head 14,6 Bulan (`C3–C10`, `Sep 29, 2025 – Des 19, 2026`) vs `v3.1 (4H+1H)`
- **`v3.1` (`N=59`, `0` cost raw)**: `+20.10R` (PF `1.54`, DD `-10.47R`) → setelah estimasi `1.0×` biaya riil (`3.55R`): **`+16.54R` (PF `1.42`, DD `-11.93R`)**.
- **`FINAL H1 + Pure Swing SL` (`C3–C10`, `N=51`, `Cost: ON`)**: **`+22.71R`** (**`+6.17R` net vs `v3.1 @ 1.0×`**, bahkan mengalahkan angka `0×` `v3.1` sebesar `+2.61R`!), PF **`1.70`**, DD **`-8.38R`** (`-3.55R` lebih dangkal), `0–3b` SL turun `25.4% → 19.6%`.
- **Dekomposisi tepat `+6.17R`**: **`+10.21R`** (eliminasi `9/9` loser micro-SL `< 0.10%`) + **`+1.08R`** (efek `Points 0.5 + 0 ATR` pada `48` trade cocok) `- 1.99R` (`2` winner batas hilang) `- 3.14R` (`3` loser batas masuk).

---

## 2. Friksi Riil, Stress Biaya & Risiko Drawdown Monte Carlo (`N = 61`)

- **Biaya riil tereksekusi**: Komisi `$201.87` + SL slip `$102.20` + BE slip `$5.72` = **`$309.79` (`3.10R`)**, rata-rata **`$5.08` (`0.0508R/trade`)**, maks **`$11.86`**, loss terburuk **`-1.12R`**, **`0/61` trade `< 0.10%`** (min `0.1006%`, median `0.1774%`).

| Skenario Friksi (`N = 61`, tanpa double-count) | Total Biaya | Net R (Avg) | PF | MaxDD | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.0×` Gross | `0.00R` | `+26.36R` (`+0.43`) | `1.70` | `-10.45R` | `0.0837` | `[-2.19, +55.65]` |
| **`1.0×` Biaya Riil TV (Exported)** | **`3.10R`** | **`+23.26R`** (`+0.38`) | **`1.58`** | **`-11.35R`** | `0.1298` | `[-5.54, +52.82]` |
| `1.5×` Biaya Riil | `4.65R` | `+21.71R` (`+0.36`) | `1.53` | `-12.00R` | `0.1597` | `[-7.25, +51.44]` |
| **`2.0×` Biaya Riil** | **`6.20R`** | **`+20.16R`** (`+0.33`) | **`1.48`** | **`-12.92R`** | `0.1915` | `[-8.84, +50.03]` |
| **`2.0×` + Extra Entry Slip `20t`** | `7.83R` | **`+18.52R`** (`+0.30`) | **`1.43`** | `-13.76R` | `0.2311` | `[-10.51, +48.44]` |

- **Simulasi Monte Carlo (10.000 acak urutan equity, `N = 61`)**:
  - Sharpe tahunan `1.26` (`+15.28R/tahun`, `40.1` trade/tahun).
  - Median MaxDD `-8.38R`, p95 `-13.19R`, p99 `-16.10R`; **`P(MaxDD > 10R) = 25.4%`**, **`P(MaxDD > 15R) = 1.85%`**; durasi *underwater* historis terpanjang `362` hari.
  - **Implikasi Sizing Akun Funded (di luar skrip)**: jangan pakai `1%–2%`/trade (peluang kena batas DD 10% funded = 25%!). Ukuran konservatif **`0.25%–0.50%` risiko/trade** menjaga p99 drawdown di `4%–8%`.

---

## 3. Stabilitas Struktural 18,3 Bulan (`N = 61`)

- **Semua 3 Sesi Mayor Profit**: `ASIA` `+4.05R` (PF `1.20`), `LDN` `+8.86R` (PF `1.76`), `NY` `+10.34R` (PF `2.22`). Di Blind OOS baru `C1–C2`, **`Non-Core` (`+2.25R`) justru mengalahkan `Core` (`-1.70R`)** — membuktikan **jangan matikan `ASIA` / `LDNC`**.
- **Kedua Entry Array Profit**: `tCISD` `+19.75R` (PF `1.89`), `FVG50` `+4.52R` (PF `1.27`). Di `C1–C2`, **`FVG50` (`+3.02R`) mengalahkan `tCISD` (`-2.47R`)** — kembali memvalidasi **`FVG Dulu`**.
- **Simetri Arah**: `SELL` `+19.30R` (PF `1.91`) & `BUY` `+3.95R` (PF `1.21`), Fisher `p = 0.4263` (simetris).
- **Live `5m` SMT (`C10` saja, `52/61` trade sebelumnya SMT-blind)**: `MANIP` **`5/7 (71.4% WR)`, `+11.57R`, PF `6.52`** (`C1–C9` 100% tanpa SMT tetap positif `+9.74R`, PF `1.26`).
- **Diagnostik `Early BE 1:1 R`**: `12/38 (31.6%)` loser sempat menyentuh `MFE >= 1.0R` (`7` di `ASIA`), **tapi** `13/23 (56.5%)` winner sempat drawdown `MAE <= -0.50R` dan `22/23` `<= -0.05R` — risiko tinggi memotong winner jika di-tuning di `N = 61`.

---

## 4. Verdict & Keputusan Produksi XAUUSD M5

- **Status**: **PROVISIONAL PASS (Siap Freeze Preset & Forward-Test Live / Paper di `2.Trigger v6.4` dengan `0.25%–0.50%` risk)** — lolos penuh pada *risk hygiene* (`0%` ATR di SL, `0/61` micro-SL, tahan `2.0× + ES20t` biaya, blind OOS `C1–C2` positif, seluruh sesi/arah/entry positif), namun belum boleh di-scale penuh karena `N = 61` (`p = 0.130`), celah OOS vs IS (`p = 0.006`), dan `52/61` trade belum memiliki data SMT `5m` live.
- **Konfigurasi XAUUSD M5 siap dikunci ke `pairs/xauusd/preset.yaml`**:
  - `irl_tf_in: "H1"`, `entry_prio: "FVG Dulu (ICT 2022)"`, `bias_align_mode: "4H + 1H Aligned"`
  - `sl_buf_mode: "Points"`, `sl_buf_val: 0.5`, `min_sl_atr: 0.0`, `min_sl_pct: 0.10`, `min_sl_action: "Skip Setup"`
  - `en_asia_kz: true`, `en_ldnc_kz: true`, `sym_comp1: "FX:XAGUSD"`
- **Langkah Selanjutnya**:
  1. Freeze preset XAUUSD di atas + rebuild `02_trigger_xauusd.pine` (v6.4) & `03_backtest_xauusd.pine` (v3.2) *(sekalian perbaiki double-count friksi di `scripts/analyze_backtest.py` dan pisahkan tag `MANIP` vs `SMT` di komentar CSV)*.
  2. Aktifkan **Forward-Test Live/Paper via Webhook** (`2.Trigger v6.4`, `5m` SMT 100% hidup!) + jalankan **Validasi Lintas Aset NASDAQ M5** (`03_backtest_nasdaq.pine` v3.2) menuju **`N >= 150–200`**.
