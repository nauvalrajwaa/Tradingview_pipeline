# Evaluasi Kuantitatif & Anti-Overfitting — Fase E3 Exp 3 (`HTF IRL = M15` + Pure ICT Swing SL)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Exp 3 (`v32_exp3_m15_irl`)**: `6` chunk kontigu (**11,0 bulan**, `2026-01-19` → `2026-12-19`, **`N = 90`** setup, `0` duplikat, `0` open leg, **`0` drift** di seluruh 126 properti) di `backtest/exports/xauusd/m5/v32_exp3_m15_irl/`
- **Konfigurasi**: `FX:XAUUSD` M5 | `4H + 1H Aligned` | **`HTF IRL = M15`** | `FVG Dulu` | **Pure Swing SL (`Points = 0.5`, `min_sl_atr = 0`, `min_sl_pct = 0.10`, `Skip Setup`)** | `Chart TF (Default)` | `Commission = 0.003%` + `Slippage = 20 ticks`
- **Laporan Raw**: [xauusd_m5_v32_exp3_m15_irl_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_exp3_m15_irl_report.md)

---

## 1. Verdict Utama: **TOLAK `M15 IRL` — PERTAHANKAN `H1 IRL` & Pure Swing SL (`0%` ATR)**

`M15 IRL` menggandakan frekuensi (`47 → 90` setup dalam 11 bulan), tetapi **merusak kualitas, memperburuk OOS secara signifikan (`-16.51R`, `p = 0.0404`), dan menggandakan Max Drawdown (`-19.83R`, `13` loss beruntun)**. Sebaliknya, perubahan ke **Pure ICT Swing SL (`Points 0.5 + 0 ATR + 0.10% Skip`)** justru berjalan bersih dan sedikit positif (`+0.73R` pada 28 trade cocok, `0/90` micro-SL).

| Perbandingan (`Cost: ON`, `Chart TF 5m` kecuali dicatat) | N | WR (TP2%) | Net R (Avg) | PF | MaxDD / Strk | `0–3b` SL | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Exp 3` (`M15 IRL`, `11.0m` `Jan–Des`)** | **90** | `34.4%` (`24.4%`) | **`+18.78R`** (`+0.21`) | **`1.30`** | **`-19.83R` / `13L`** | `20.0%` | `0.2845` (NS) | `[-14.46, +53.32]` |
| `Exp 3` OOS (`C1–C2`, `Jan 19 – Mei 9`) | 33 | **`15.2%`** (`12.1%`) | **`-16.51R`** (`-0.50`) | **`0.44`** | `-19.83R / 13L` | `39.4%` | **`0.0404`** *(rugi sig.)* | `[-30.16, -0.35]` |
| `Exp 3` IS (`C3–C6`, `Mei 11 – Des 19`) | 57 | `45.6%` (`31.6%`) | `+35.28R` (`+0.62`) | `2.08` | `-5.24R / 5L` | `8.8%` | `0.0196` | `[+6.63, +65.06]` |
| **`v3.1 H1 IRL` (`Jan–Des`, est `1.0×` cost)** | 47 | `44.7%` (`34.0%`) | **`+27.12R`** (`+0.58`) | **`1.98`** | `-9.59R / 9L` | `25.5%` | **`0.0460`** | `[+1.15, +53.94]` |
| **`v3.1 H1 IRL` `SL>=0.10%` (`Jan–Des`, `1.0×` est)** | **42** | **`50.0%`** (`38.1%`) | **`+32.81R`** (`+0.78`) | **`2.49`** | **`-8.40R` / `8L`** | `19.0%` | **`0.0140`** | **`[+8.32, +57.50]`** |
| `v3.1 H1` OOS `SL>=0.10%` (`Jan–Mei`, `1.0×` est) | 17 | `29.4%` (`29.4%`) | **`+2.92R`** (`+0.17`) | `1.23` | `-6.34R / 6L` | `41.2%` | `0.7208` | `[-10.05, +19.38]` |
| **`Exp 3 C6` (`M15 IRL`, `Okt 26–Des 19`, `5m` SMT)** | 16 | `50.0%` (`37.5%`) | `+12.87R` (`+0.80`) | `2.52` | `-3.22R / 3L` | `18.8%` | `0.1296` | `[-1.86, +28.68]` |
| **`Exp 1 C5` (`H1 IRL`, `Okt 26–Des 19`, `5m` SMT)** | 10 | **`70.0%`** (`50.0%`) | **`+14.23R`** (`+1.42`) | **`5.53`** | **`-1.13R` / `1L`** | `10.0%` | **`0.0445`** | `[+3.12, +24.94]` |

---

## 2. Bukti *Trade-by-Trade* Kenapa `M15 IRL` Merusak Edge

1. **Banjir 62 Trade Noise `M15` yang Menggusur 14 Setup `H1` Berkualitas Tinggi (`p = 0.0133`)**:
   - **28 trade cocok (`Exp 3` vs `v3.1`)**: WR identik `11/28 (39.3%)`, `Exp 3 +15.53R` vs `v3.1 +14.80R` → perubahan ke **Pure Swing SL (`Points 0.5 + 0 ATR`)** menyumbang **`+0.73R`** (sama di `C6`: `+0.49R` pada 7 trade cocok).
   - **62 trade tambahan khusus `M15`**: `20/62 (32.3%)`, hanya **`+3.25R` (`+0.052R`/trade, PF `1.07`, DD `-18.77R`)** — di OOS ambruk `3/22 (-13.32R, PF 0.33)`. Sebanyak `53/62 (85.5%)` adalah `IRL->ERL` yang merugi `-3.92R` (PF `0.90`).
   - **14 trade `H1` valid (`SL >= 0.10%`) yang hilang akibat digantikan zona `M15`**: **`10/14 (71.4% WR)`, `+17.93R` (`+1.281R`/trade)**! Uji Fisher antara 62 trade tambahan vs 14 trade `H1` yang hilang: **`p = 0.0133`**!
   - Di **Chunk 6 (`Okt 26 – Des 19`, `5m` SMT live)**: `M15` kehilangan **3/3 winner `H1` ber-SMT** (`11-12 MANIP +2.65R`, `11-17 SS +0.96R`, `12-08 Rank S +3.45R` = **`+7.07R`**).
2. **Sesi & Arah Ikut Rusak di `M15`**:
   - **`NY-AM`** (sesi terkuat di `H1`: `+13.82R`, PF `4.30`) ambruk menjadi **`-5.52R` (`25.0%` WR, PF `0.65`)** karena FVG M15 mudah ditembus volatilitas NY-AM.
   - Asimetri arah muncul kembali: **`SELL +26.64R` (PF `1.98`)** vs **`BUY -7.86R` (PF `0.77`, MWU `p = 0.0173`)**.
   - `ASIA` berbalik ekstrem antar rezim: OOS `-12.26R` (`1/16`) → IS `+23.05R` (`12/24`, PF `2.83`).
3. **Audit Friksi & Pure Swing SL (`0%` ATR)**:
   - Total biaya riil `N = 90`: `$458.22` (`4.58R`), rata-rata `$5.09` (`0.051R`), maks `$10.28`, loss terburuk `-1.10R`, **`0/90` `< 0.10%`**.
   - Stress biaya `Exp 3` (`N = 90`): `1.5×` `+16.49R` (PF `1.26`), `2.0×` `+14.19R` (PF `1.22`, `p = 0.418`).
4. **Diagnostik `MFE >= 1.0R` Loser**:
   - `17/59 (28.8%)` loser sempat menyentuh `MFE >= 1.0R` (`ASIA 9`, `NY-AM 6`, `LDN/SB 2`), **tetapi** `16/31` winner juga sempat mengalami `MAE <= -0.50R` (urutan path tidak terlihat di `.xlsx`, sehingga `BE 1:1R` harus diuji live jika ingin dievaluasi).

---

## 3. Rangkuman Seluruh Eksperimen XAUUSD M5 & Langkah Selanjutnya

| Eksperimen XAUUSD M5 | Hasil Utama | Keputusan |
| :--- | :--- | :---: |
| **Exp 0 (`SMT 60m`)** | `-1.65R` gross vs `5m`; `C1–C4` SMT `-3.55R`; matikan `90m` | **TOLAK** → tetap `Chart TF (5m)` |
| **Exp 1 (`min_sl_pct = 0.10 + Skip`)** | **`+3.54R` murni** (`PF 1.82 → 2.12`), max cost **`-49%`**, `0` winner rusak | **TERIMA** *(risk-hygiene floor)* |
| **Exp 2 (`tCISD / iFVG Dulu`)** | **`-7.21R`** vs `FVG Dulu` (selection bias; bangkitkan 3 loser + hilangkan 3 winner) | **TOLAK** → tetap `FVG Dulu` |
| **Exp 3 (`M15 IRL` + Pure Swing SL)** | `M15 IRL` **GAGAL** (`PF 1.30`, OOS `-16.51R`, DD `-19.83R`); **Pure Swing SL (`Points 0.5, 0 ATR`)** bersih **`+0.73R`** pada trade cocok | **TOLAK `M15`** → kembali **`H1 IRL`**; **TERIMA Pure Swing SL** |

**Konfigurasi Final Pemenang XAUUSD M5**:
`HTF IRL = H1` | `Prioritas = FVG Dulu (ICT 2022)` | `Mode Buffer SL = Points (0.5)` | `min_sl_atr = 0` | `min_sl_pct = 0.10` + `Skip Setup` | `Bias = 4H + 1H Aligned` | `SMT = Chart TF (5m)` | `Cost: ON`.

**Langkah Selanjutnya**:
1. **Benchmark Final XAUUSD M5 (8 chunk penuh, `Sep 2025 – Des 2026`)** memakai konfigurasi pemenang di atas (`H1 IRL` + `Pure Swing SL` + `0.10% Skip` + `Chart TF 5m`) agar kita punya angka final 14,6 bulan yang 100% terverifikasi live (target estimasi `~+32R`, PF `~2.3–2.5`).
2. *(Opsional terakhir di XAUUSD)* Uji **`be_trigger_mode = "1:1 R (Early BE)"`** di atas Benchmark Final tersebut — lalu lanjut validasi lintas aset **NASDAQ M5** untuk mencapai `N >= 150–200` sebelum mengunci `preset.yaml` (Fase E4).
