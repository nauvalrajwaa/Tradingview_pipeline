# Evaluasi 22,0 Bulan & Uji A/B `BE Off` vs `BE On` — XAUUSD M5 (`N = 80`)

- **Tanggal Audit**: `2026-12-20`
- **Dataset Exp 4 (`v32_exp4_nobe`)**: `12` chunk kontigu (**22,0 bulan**, `2025-02-17` → `2026-12-19`, **`N = 80`** setup, `0` duplikat setelah menghapus 1 salinan kembar `May–Jul`, `0` open leg, **`0` drift** di seluruh 126 properti) di `backtest/exports/xauusd/m5/v32_exp4_nobe/`
- **Konfigurasi**: Preset terkunci XAUUSD M5 (`H1 IRL`, `FVG Dulu`, `4H+1H`, Pure Swing SL `Points 0.5 / 0 ATR / 0.10% Skip`, `Chart TF 5m`, `Cost: ON`) dengan **1 perubahan saja**: `Mode Trigger True BE = "Off (Hold Full ke TP2)"` (`tp1_qty_pct = 50%`)
- **Laporan Raw**: [xauusd_m5_v32_exp4_nobe_report.md](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/backtest/reports/xauusd_m5_v32_exp4_nobe_report.md)

---

## 1. Verdict Uji A/B Murni 1-Variabel: **`BE Off` KALAH TELAK (`5/5` Runner Kena SL!)**

Pada overlap identik **18,3 bulan (`9 Jun 2025 – 19 Des 2026`, `N = 61`)**, `57/61` trade 100% identik, `0` trade bergeser/terblokir, dan **seluruh `4/4` (`100%`) bekas trade `TP1+BE` jebol lurus kena SL awal (`0/4` kembali ke TP2)** — plus `1` lagi di `2025-05-21` (**`5/5` total across 22 bulan**):

| Tanggal Trade | Dir / Sesi | `BE On` (`TP1+BE`) | `BE Off` (`TP1+SL`) | Selisih R |
| :--- | :---: | :---: | :---: | :---: |
| `2025-05-21 18:45` *(C2)* | SELL `NY-AM` | `~+0.97R` *(est)* | `+0.47R` | **`~-0.50R`** |
| `2025-12-15 11:30` *(C6)* | BUY `ASIA` | `+1.44R` | `+0.93R` | **`-0.51R`** |
| `2026-08-25 14:30` *(C10)* | SELL `LDN/SB` | `+1.13R` | `+0.63R` | **`-0.51R`** |
| `2026-09-18 19:35` *(C11)* | SELL `NY-AM` | `+1.03R` | `+0.52R` | **`-0.51R`** |
| `2026-10-27 14:20` *(C12)* | SELL `LDN` | `+1.29R` | `+0.78R` | **`-0.50R`** |
| **Total 18,3 bln (`N = 61`)** | — | **`+23.26R` (PF `1.58`, DD `-11.35R`)** | `+21.23R` (PF `1.53`, DD `-11.86R`) | **`-2.03R`** |

- **Keputusan BE & Partial**: **PERTAHANKAN `Mode Trigger True BE = "TP1 Hit (Partial + BE)"` dan `tp1_qty_pct = 50%`** (jangan ubah `pairs/xauusd/preset.yaml`). `BE Off` kalah di setiap metrik; sementara `TP1 = 0% + BE On` hanya beda kecil `+3.87R` di `N=80` (`p = 0.330` NS) dengan harga streak memburuk `12L → 15L` dan DD `-19.05R` (tidak layak dioprek di 26 trade TP1+).

---

## 2. Reality Check 22,0 Bulan (Termasuk Ultra-Blind OOS `Feb–Jun 2025`)

Tambahan 2 chunk baru (`C1–C2: 17 Feb – 7 Jun 2025`, `N = 19`) memberi gambaran paling jujur dan sangat penting sebelum mempertaruhkan modal Funded:

| Periode (`EXP4 BE Off`, `seed=42`, 10k) | N | WR (TP1+/TP2) | Net R (Avg) | PF | MaxDD / Strk | `0–3b` SL | Sign-Flip `p` | Boot 95% CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C1–C2 ULTRA-BLIND OOS** (`17 Feb–7 Jun 2025`) | `19` | `15.8% / 10.5%` | **`-9.92R`** (`-0.52`) | **`0.41`** | `-14.34R / 12L` | **`42.1%`** | `0.1275` | `[-20.04, +3.36]` |
| C3–C4 Prior Blind OOS (`9 Jun–27 Sep 2025`) | `10` | `30.0% / 30.0%` | `+0.55R` (`+0.05`) | `1.07` | `-3.28R / 3L` | `10.0%` | `0.9222` | `[-10.65, +11.92]` |
| C5–C8 Prior OOS (`29 Sep 2025–9 Mei 2026`) | `28` | `21.4% / 17.9%` | `-6.26R` (`-0.22`) | `0.73` | `-8.58R / 7L` | `32.1%` | `0.4938` | `[-21.25, +12.08]` |
| **C1–C8 Gabungan OOS (`14,7 bln`, 0% SMT)** | **`57`** | `21.1% / 17.5%` | **`-15.63R`** (`-0.27`) | **`0.67`** | **`-18.92R / 12L`** | `31.6%` | `0.1938` | `[-37.83, +8.92]` |
| C9–C12 IS (`7,3 bln`, `11 Mei–19 Des 2026`) | `23` | `60.9% / 47.8%` | **`+26.94R`** (`+1.17`) | `3.86` | `-2.12R / 2L` | `4.3%` | **`0.0117`** | `[+8.52, +45.40]` |
| **FULL 22,0 BLN (`BE Off`, `1.0×` cost)** | **`80`** | `32.5% / 26.2%` | **`+11.31R`** (`+0.14`) | **`1.20`** | **`-18.92R / 12L`** | `23.8%` | `0.4920` | `[-20.37, +43.52]` |
| *Estimasi FULL 22,0 BLN dengan **`BE On`*** | `80` | `32.5% / 26.2%` | **`+13.84R`** (`+0.17`) | **`1.24`** | **`-17.91R / 12L`** | `23.8%` | `0.4015` | — |

### Temuan Kritis Terpenting (Transparansi Penuh)
1. **Tanpa SMT `5m`, struktur murni `20,3` bulan nyaris *breakeven***:
   - `C1–C11` (`71/80 = 89%` trade, `0%` SMT): **`-1.70R` (`PF 0.97`)** di `BE Off` (**`+0.32R`, `PF 1.01`** estimasi `BE On`).
   - `C12` (`9` trade, **satu-satunya chunk dengan SMT `5m` live**): **`+13.01R`** (`+13.51R` `BE On`) = **`~98%–115%` dari seluruh profit 22 bulan** (`MANIP 5/7 = 71.4% WR, +11.06R, PF 6.28`)!
2. **Risiko Drawdown 22 Bulan Sangat Nyata**:
   - Durasi *underwater* historis mencapai **`601` hari** (`Mar 2025 → Okt 2026`), Sharpe `0.51` (`0.62` `BE On`).
   - Monte Carlo 10.000 jalur (`BE On` est): **`P(MaxDD > 10R) = 73.0%`**, **`P(MaxDD > 15R) = 20.4%`**.
   - **Implikasi status**: Status XAUUSD M5 diturunkan dari *Provisional Pass* menjadi **Watchlist / Paper & Webhook Forward-Test Only** — **JANGAN langsung pakai modal Funded penuh** sebelum forward-test live membuktikan kontribusi SMT `5m`! (Jika nanti diuji di modal kecil, batasi ketat **`0.20%–0.25%`/trade**.)
3. **Friksi Riil & Guard `0.10%` Tetap Terbukti Kokoh**:
   - `0/80` trade `< 0.10%`, total biaya riil `$418.07` (`4.18R`, rata-rata `$5.23 = 0.052R`), loss terburuk `-1.12R`, tetap positif hingga stress `2.0× + ES20t` (`+4.89R`, PF `1.08`).
   - Non-Core (`ASIA + LDNC`) kembali mengalahkan Core di kedua jendela OOS → keputusan tidak mematikan `ASIA` tetap benar.

---

## 3. Langkah Selanjutnya yang Paling Rasional

1. **Biarkan `pairs/xauusd/preset.yaml` tetap pada versi terkunci (`BE On`, `50%` TP1, `H1 IRL`, `FVG Dulu`, Pure Swing SL `Points 0.5 / 0 ATR / 0.10% Skip`)** — **berhenti mengutak-atik parameter XAUUSD** di Replay (karena 89% datanya SMT-blind).
2. **Jalankan 2 jalur pembuktian yang sebenarnya**:
   - **Jalur 1 (Live SMT Proof untuk XAUUSD)**: pasang [02_trigger_xauusd.pine](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/pairs/xauusd/02_trigger_xauusd.pine) (**v6.4**) untuk **paper / webhook forward-test 30–50 trade** saat **`5m` SMT hidup 100% setiap hari**.
   - **Jalur 2 (Validasi Lintas Aset NASDAQ M5)**: uji [03_backtest_nasdaq.pine](file:///Users/user/Downloads/03_TRADE/Tradingview_pipeline/pairs/nasdaq/03_backtest_nasdaq.pine) (**v3.2**, `OANDA:NAS100USD`, Triad 3-aset `NAS100 + SPX500 + US30`, `Chart TF 5m`, `Cost: ON`) untuk mengecek apakah mesin ICT + GxT Triad menunjukkan *edge* struktural lebih kuat pada indeks AS menuju **`N >= 150–200`**.
