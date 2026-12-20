# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 10:40`
- **Source Chunks**: 7 file(s) (`01_2025-11-24_to_2026-01-17.xlsx, 02_2026-01-19_to_2026-03-14.xlsx, 03_2026-03-16_to_2026-05-08.xlsx, 04_2026-05-11_to_2026-07-04.xlsx, 05_2026-07-06_to_2026-08-29.xlsx, 06_2026-08-31_to_2026-10-24.xlsx, 07_2026-10-26_to_2026-12-19.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2025-11-24 12:40` → `2026-12-17 19:20` (~`389` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`FX:XAGUSD` / `TVC:DXY`) | Commission=`0.003` | Slippage=`20 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 54`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **54** | 14 TP2 / 7 TP1+BE / 33 SL |
| **Win Rate (TP1+ / Full TP2)** | **38.9% / 25.9%** | 21/54 mencapai TP1+, 14/54 penuh ke TP2 |
| **Net Return (R / USD)** | **+14.57R** (`$1,456.85`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.27R** | Payoff Ratio `2.23×` |
| **Profit Factor** | **1.42** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-7.38R** | Return/MaxDD `1.98×`, Max Loss Streak `7` |
| **Trade Frequency & Max Dry Spell** | **0.97 / minggu** | Jeda terpanjang tanpa trade: `33` hari |
| **Avg / Median Holding Time** | **27.9b (2.3j) / 16b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **49.8b vs 14.0b** | Winner rata-rata `4.2j`, Loser `1.2j` |

## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)

| Skenario Biaya | Asumsi Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Export (0×)** | `-0.00R` | +14.57R | +0.27R | 1.42 | -7.38R |
| **Realistic 1.0× (Gold CFD ~0.10R)** | `-0.10R` | +9.17R | +0.17R | 1.24 | -8.08R |
| **Stress 1.5× (~0.15R)** | `-0.15R` | +6.47R | +0.12R | 1.16 | -9.48R |
| **Heavy Stress 2.0× (~0.20R)** | `-0.20R` | +3.77R | +0.07R | 1.09 | -11.13R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2025-11-24 12:40` | SELL | **A** | `ASIA` | `NONE` | `IRL->IRL` | `tCISD` | `2.1/2.7` | **SL** | **-1.02R** | `+0.63R` | `-1.01R` | `- / 23b` |
| 2 | `2025-12-09 19:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.3` | **SL** | **-1.07R** | `+0.53R` | `-1.05R` | `- / 7b` |
| 3 | `2025-12-10 22:55` | SELL | **A** | `LDNC/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/2.9` | **SL** | **-1.04R** | `+0.00R` | `-1.03R` | `- / 7b` |
| 4 | `2025-12-15 11:30` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `iFVG` | `2.9/3.7` | **TP1+BE** | **+1.41R** | `+3.24R` | `-0.41R` | `51b / 118b` |
| 5 | `2025-12-19 15:15` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.6` | **SL** | **-1.09R** | `+0.49R` | `-1.06R` | `- / 5b` |
| 6 | `2025-12-19 21:25` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/2.8` | **SL** | **-1.07R** | `+0.24R` | `-1.05R` | `- / 2b` |
| 7 | `2026-01-22 16:20` | BUY | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.07R** | `+0.32R` | `-1.05R` | `- / 2b` |
| 8 | `2026-02-16 10:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->IRL` | `tCISD` | `2.3/4.0` | **TP1+TP2** | **+3.11R** | `+3.96R` | `-0.69R` | `7b / 22b` |
| 9 | `2026-02-20 09:20` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.0` | **SL** | **-1.04R** | `+1.32R` | `-1.03R` | `- / 43b` |
| 10 | `2026-02-25 15:50` | BUY | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.8/3.5` | **SL** | **-1.06R** | `+0.29R` | `-1.04R` | `- / 2b` |
| 11 | `2026-02-26 09:55` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/4.0` | **SL** | **-1.04R** | `+0.17R` | `-1.02R` | `- / 14b` |
| 12 | `2026-02-26 15:50` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->IRL` | `tCISD` | `2.5/4.0` | **TP1+TP2** | **+3.18R** | `+3.95R` | `-0.84R` | `68b / 68b` |
| 13 | `2026-03-17 07:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.08R** | `+2.28R` | `-1.06R` | `- / 16b` |
| 14 | `2026-03-19 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **SL** | **-1.03R** | `+0.00R` | `-1.02R` | `- / 2b` |
| 15 | `2026-03-20 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.6` | **TP1+TP2** | **+2.83R** | `+3.59R` | `-0.46R` | `7b / 25b` |
| 16 | `2026-03-25 15:00` | SELL | **S** | `LDN/SB` | `MANIP` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **SL** | **-1.02R** | `+0.09R` | `-1.02R` | `- / 3b` |
| 17 | `2026-03-27 20:25` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.8/3.5` | **TP1+TP2** | **+3.14R** | `+3.46R` | `-0.81R` | `7b / 8b` |
| 18 | `2026-03-30 15:40` | BUY | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.0/3.5` | **TP1+BE** | **+0.96R** | `+2.38R` | `-0.55R` | `37b / 61b` |
| 19 | `2026-04-17 07:50` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **SL** | **-1.04R** | `+0.04R` | `-1.03R` | `- / 3b` |
| 20 | `2026-04-21 14:05` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 1b` |
| 21 | `2026-04-21 20:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.02R** | `+0.16R` | `-1.01R` | `- / 9b` |
| 22 | `2026-04-24 07:45` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.06R** | `+1.89R` | `-1.04R` | `- / 18b` |
| 23 | `2026-05-05 07:35` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **SL** | **-1.05R** | `+0.00R` | `-1.03R` | `- / 3b` |
| 24 | `2026-05-07 08:05` | SELL | **S** | `ASIA` | `MANIP` | `ERL->IRL` | `tCISD` | `3.0/4.0` | **SL** | **-1.09R** | `+0.00R` | `-1.06R` | `- / 1b` |
| 25 | `2026-05-29 09:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `iFVG` | `3.0/4.0` | **SL** | **-1.03R** | `+1.15R` | `-1.02R` | `- / 48b` |
| 26 | `2026-06-03 19:10` | SELL | **A** | `NY-AM` | `MANIP` | `NO_NARR` | `tCISD` | `2.0/2.5` | **TP1+TP2** | **+2.24R** | `+2.50R` | `-0.82R` | `18b / 18b` |
| 27 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.2/3.1` | **SL** | **-1.02R** | `+0.00R` | `-1.02R` | `- / 4b` |
| 28 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `MANIP` | `IRL->ERL` | `tCISD` | `2.4/3.3` | **TP1+TP2** | **+2.83R** | `+3.32R` | `-0.84R` | `26b / 30b` |
| 29 | `2026-06-29 08:00` | BUY | **S** | `ASIA` | `MANIP` | `IRL->IRL` | `tCISD` | `3.0/4.0` | **SL** | **-1.03R** | `+1.39R` | `-1.02R` | `- / 54b` |
| 30 | `2026-07-02 09:10` | SELL | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `3.0/3.9` | **SL** | **-1.10R** | `+0.00R` | `-1.07R` | `- / 1b` |
| 31 | `2026-07-06 22:10` | BUY | **A** | `LDNC` | `MANIP` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **TP1+BE** | **+1.03R** | `+2.53R` | `-0.65R` | `3b / 12b` |
| 32 | `2026-07-07 15:00` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.1/2.7` | **SL** | **-1.06R** | `+0.00R` | `-1.04R` | `- / 2b` |
| 33 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/3.1` | **SL** | **-1.04R** | `+0.37R` | `-1.02R` | `- / 7b` |
| 34 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.31R** | `+3.64R` | `-0.84R` | `147b / 182b` |
| 35 | `2026-07-23 08:40` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **TP1+TP2** | **+2.55R** | `+2.83R` | `-0.42R` | `72b / 115b` |
| 36 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.74R** | `+3.03R` | `-0.57R` | `78b / 78b` |
| 37 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.8` | **TP1+TP2** | **+3.35R** | `+3.75R` | `-0.20R` | `81b / 85b` |
| 38 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.4` | **TP1+TP2** | **+3.07R** | `+3.39R` | `-0.51R` | `35b / 38b` |
| 39 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.5` | **TP1+BE** | **+1.08R** | `+2.83R` | `-0.38R` | `7b / 10b` |
| 40 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **TP1+TP2** | **+3.46R** | `+3.98R` | `-0.43R` | `19b / 23b` |
| 41 | `2026-09-14 19:05` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/2.8` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 2b` |
| 42 | `2026-09-18 18:55` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/3.7` | **TP1+BE** | **+1.06R** | `+2.95R` | `-0.47R` | `23b / 54b` |
| 43 | `2026-10-08 18:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.0` | **SL** | **-1.06R** | `+1.30R` | `-1.04R` | `- / 16b` |
| 44 | `2026-10-12 22:15` | BUY | **A** | `LDNC` | `MANIP` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **SL** | **-1.07R** | `+0.33R` | `-1.05R` | `- / 14b` |
| 45 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/4.0` | **SL** | **-1.02R** | `+0.37R` | `-1.01R` | `- / 15b` |
| 46 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `tCISD` | `3.0/4.0` | **TP1+BE** | **+1.43R** | `+3.08R` | `-0.19R` | `18b / 40b` |
| 47 | `2026-10-29 15:00` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.6` | **SL** | **-1.05R** | `+1.67R` | `-1.04R` | `- / 37b` |
| 48 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.65R** | `+3.28R` | `-0.87R` | `0b / 1b` |
| 49 | `2026-11-16 17:00` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.07R** | `+0.50R` | `-1.05R` | `- / 3b` |
| 50 | `2026-11-17 15:45` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.0/3.4` | **TP1+BE** | **+0.96R** | `+2.22R` | `-0.40R` | `18b / 36b` |
| 51 | `2026-12-07 11:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.2` | **SL** | **-1.03R** | `+1.27R` | `-1.02R` | `- / 49b` |
| 52 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+TP2** | **+2.92R** | `+3.81R` | `-0.61R` | `15b / 22b` |
| 53 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.1` | **SL** | **-1.04R** | `+0.26R` | `-1.03R` | `- / 6b` |
| 54 | `2026-12-17 15:50` | SELL | **A** | `LDN/SB` | `NONE` | `ERL->IRL` | `tCISD` | `3.0/3.8` | **SL** | **-1.06R** | `+1.41R` | `-1.05R` | `- / 42b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-11** | 1 | 0.0% (0/1) | 0.0% | -1.02R | -1.02R | 0.00 | 0.63R | 23.0 |
| **2025-12** | 5 | 20.0% (1/5) | 0.0% | -2.86R | -0.57R | 0.33 | 0.90R | 27.8 |
| **2026-01** | 1 | 0.0% (0/1) | 0.0% | -1.07R | -1.07R | 0.00 | 0.32R | 2.0 |
| **2026-02** | 5 | 40.0% (2/5) | 40.0% | +3.15R | +0.63R | 2.00 | 1.94R | 29.8 |
| **2026-03** | 6 | 50.0% (3/6) | 33.3% | +3.80R | +0.63R | 2.21 | 1.97R | 19.2 |
| **2026-04** | 4 | 0.0% (0/4) | 0.0% | -4.21R | -1.05R | 0.00 | 0.52R | 7.8 |
| **2026-05** | 3 | 0.0% (0/3) | 0.0% | -3.17R | -1.06R | 0.00 | 0.38R | 17.3 |
| **2026-06** | 4 | 50.0% (2/4) | 50.0% | +3.02R | +0.75R | 2.47 | 1.80R | 26.5 |
| **2026-07** | 8 | 62.5% (5/8) | 50.0% | +9.79R | +1.22R | 4.06 | 2.02R | 60.2 |
| **2026-08** | 2 | 100.0% (2/2) | 50.0% | +4.15R | +2.07R | 99.90 | 3.11R | 24.0 |
| **2026-09** | 3 | 66.7% (2/3) | 33.3% | +3.44R | +1.15R | 4.17 | 2.31R | 26.3 |
| **2026-10** | 5 | 20.0% (1/5) | 0.0% | -2.77R | -0.55R | 0.34 | 1.35R | 24.4 |
| **2026-11** | 3 | 66.7% (2/3) | 33.3% | +2.55R | +0.85R | 3.39 | 2.00R | 13.3 |
| **2026-12** | 4 | 25.0% (1/4) | 25.0% | -0.22R | -0.05R | 0.93 | 1.69R | 29.8 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Core (LDN + LDN/SB + NY-AM)** | 30 | 46.7% (14/30) | 30.0% | +14.65R | +0.49R | 1.87 | 1.70R | 26.3 |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 24 | 29.2% (7/24) | 20.8% | -0.08R | -0.00R | 1.00 | 1.46R | 29.9 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 21 | 28.6% (6/21) | 23.8% | +1.01R | +0.05R | 1.06 | 1.53R | 32.6 |
| **LDN** | 19 | 42.1% (8/19) | 15.8% | +2.87R | +0.15R | 1.25 | 1.52R | 21.7 |
| **NY** | 14 | 50.0% (7/14) | 42.9% | +10.69R | +0.76R | 2.45 | 1.80R | 29.2 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 21 | 28.6% (6/21) | 23.8% | +1.01R | +0.05R | 1.06 | 1.53R | 32.6 |
| **NY-AM** | 14 | 50.0% (7/14) | 42.9% | +10.69R | +0.76R | 2.45 | 1.80R | 29.2 |
| **LDN/SB** | 10 | 30.0% (3/10) | 10.0% | -2.18R | -0.22R | 0.71 | 1.28R | 20.3 |
| **LDN** | 6 | 66.7% (4/6) | 33.3% | +6.14R | +1.02R | 3.85 | 2.19R | 29.5 |
| **LDNC** | 2 | 50.0% (1/2) | 0.0% | -0.04R | -0.02R | 0.96 | 1.43R | 13.0 |
| **LDNC/SB** | 1 | 0.0% (0/1) | 0.0% | -1.04R | -1.04R | 0.00 | 0.00R | 7.0 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 39 | 38.5% (15/39) | 28.2% | +12.95R | +0.33R | 1.51 | 1.64R | 31.5 |
| **MANIP** | 15 | 40.0% (6/15) | 20.0% | +1.62R | +0.11R | 1.17 | 1.47R | 18.7 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 50 | 42.0% (21/50) | 28.0% | +18.74R | +0.37R | 1.61 | 1.67R | 28.0 |
| **Rank S** | 4 | 0.0% (0/4) | 0.0% | -4.17R | -1.04R | 0.00 | 0.66R | 26.5 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 52 | 38.5% (20/52) | 26.9% | +14.19R | +0.27R | 1.42 | 1.57R | 25.8 |
| **iFVG** | 2 | 50.0% (1/2) | 0.0% | +0.38R | +0.19R | 1.36 | 2.19R | 83.0 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 38 | 36.8% (14/38) | 23.7% | +6.85R | +0.18R | 1.27 | 1.56R | 29.7 |
| **IRL->IRL** | 6 | 50.0% (3/6) | 50.0% | +6.35R | +1.06R | 3.06 | 2.23R | 29.8 |
| **NO_NARR** | 5 | 60.0% (3/5) | 20.0% | +2.51R | +0.50R | 2.19 | 1.62R | 19.6 |
| **ERL->IRL** | 3 | 33.3% (1/3) | 33.3% | +0.92R | +0.31R | 1.43 | 1.60R | 27.0 |
| **ERL->ERL** | 2 | 0.0% (0/2) | 0.0% | -2.06R | -1.03R | 0.00 | 0.37R | 11.0 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 34 | 38.2% (13/34) | 26.5% | +8.67R | +0.25R | 1.39 | 1.57R | 29.9 |
| **BUY** | 20 | 40.0% (8/20) | 25.0% | +5.90R | +0.29R | 1.47 | 1.64R | 24.4 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 54 | 38.9% (21/54) | 25.9% | +14.57R | +0.27R | 1.42 | 1.60R | 27.9 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 54 | 38.9% (21/54) | 25.9% | +14.57R | +0.27R | 1.42 | 1.60R | 27.9 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +14.57R | +0.27R | 1.42 | `0.00R` |
| **Cap TP2 <= 3.5R** | +13.43R | +0.25R | 1.39 | `-1.13R` |
| **Cap TP2 <= 4.0R** | +14.55R | +0.27R | 1.42 | `-0.02R` |
| **Cap TP2 <= 4.5R** | +14.55R | +0.27R | 1.42 | `-0.02R` |
| **Cap TP2 <= 5.0R** | +14.55R | +0.27R | 1.42 | `-0.02R` |

## 6. Data Integrity & Structural Alerts

- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `1` chunk lama (`01_2025-11-24_to_2026-01-17.xlsx`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT.
