# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 11:27`
- **Source Chunks**: 10 file(s) (`01_2025-06-09_to_2025-08-02.xlsx, 02_2025-08-04_to_2025-09-27.xlsx, 03_2025-09-29_to_2025-11-22.xlsx, 04_2025-11-24_to_2026-01-17.xlsx, 05_2026-01-19_to_2026-03-14.xlsx, 06_2026-03-16_to_2026-05-09.xlsx, 07_2026-05-11_to_2026-07-04.xlsx, 08_2026-07-06_to_2026-08-29.xlsx, 09_2026-08-31_to_2026-10-24.xlsx, 10_2026-10-26_to_2026-12-19.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2025-06-09 21:40` → `2026-12-18 17:10` (~`557` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`FX:XAGUSD` / `TVC:DXY`) | Commission=`0.003` | Slippage=`20 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 61`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **61** | 19 TP2 / 4 TP1+BE / 38 SL |
| **Win Rate (TP1+ / Full TP2)** | **37.7% / 31.1%** | 23/61 mencapai TP1+, 19/61 penuh ke TP2 |
| **Net Return (R / USD)** | **+23.26R** (`$2,325.76`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.38R** | Payoff Ratio `2.61×` |
| **Profit Factor** | **1.58** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-11.35R** | Return/MaxDD `2.05×`, Max Loss Streak `10` |
| **Trade Frequency & Max Dry Spell** | **0.77 / minggu** | Jeda terpanjang tanpa trade: `33` hari |
| **Avg / Median Holding Time** | **33.7b (2.8j) / 14b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **57.5b vs 19.3b** | Winner rata-rata `4.8j`, Loser `1.6j` |

## 2. Friction Stress Test (Baked Broker Cost + Additional Stress)

> **Baked Cost Active**: Export TradingView ini sudah memotong `Commission = 0.003` dan `Slippage = 20 ticks` langsung di dalam `Net R`. Baris di bawah menambahkan stress ekstra di atas biaya riil tersebut (tanpa *double-counting*).

| Skenario Biaya | Tambahan Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Exported Real Cost (1.0× baked)** | `-0.00R` | +23.26R | +0.38R | 1.58 | -11.35R |
| **Extra Stress (+0.05R / ~2.0×)** | `-0.05R` | +20.21R | +0.33R | 1.48 | -12.74R |
| **Heavy Extra (+0.10R / ~3.0×)** | `-0.10R` | +17.16R | +0.28R | 1.39 | -14.39R |
| **Extreme Extra (+0.15R / ~4.0×)** | `-0.15R` | +14.11R | +0.23R | 1.31 | -16.04R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2025-06-09 21:40` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `2.4/3.0` | **TP1+TP2** | **+2.66R** | `+3.00R` | `-0.12R` | `20b / 26b` |
| 2 | `2025-07-02 07:25` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.08R** | `+0.73R` | `-1.06R` | `- / 12b` |
| 3 | `2025-07-16 09:30` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/2.6` | **SL** | **-1.07R** | `+0.97R` | `-1.05R` | `- / 24b` |
| 4 | `2025-07-29 22:45` | BUY | **A** | `LDNC/SB` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/3.3` | **SL** | **-1.04R** | `+1.25R` | `-1.03R` | `- / 242b` |
| 5 | `2025-08-11 10:50` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.3` | **TP1+TP2** | **+2.92R** | `+3.24R` | `-0.86R` | `31b / 32b` |
| 6 | `2025-08-21 19:35` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.1` | **SL** | **-1.07R** | `+1.12R` | `-1.05R` | `- / 14b` |
| 7 | `2025-08-21 22:25` | SELL | **A** | `LDNC` | `NONE` | `IRL->ERL` | `FVG50` | `2.3/2.8` | **TP1+TP2** | **+2.51R** | `+2.79R` | `-0.63R` | `148b / 237b` |
| 8 | `2025-08-25 14:10` | BUY | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.0` | **SL** | **-1.12R** | `+0.19R` | `-1.09R` | `- / 10b` |
| 9 | `2025-08-27 14:45` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.10R** | `+0.00R` | `-1.08R` | `- / 3b` |
| 10 | `2025-09-18 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/4.0` | **SL** | **-1.06R** | `+0.00R` | `-1.05R` | `- / 5b` |
| 11 | `2025-10-02 14:05` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 2b` |
| 12 | `2025-10-09 08:50` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `2.2/3.9` | **SL** | **-1.02R** | `+0.00R` | `-1.01R` | `- / 5b` |
| 13 | `2025-11-06 08:20` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.9/3.6` | **SL** | **-1.07R** | `+0.69R` | `-1.05R` | `- / 8b` |
| 14 | `2025-11-14 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.0/3.5` | **SL** | **-1.04R** | `+0.62R` | `-1.03R` | `- / 5b` |
| 15 | `2025-11-21 12:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.05R** | `+1.82R` | `-1.03R` | `- / 12b` |
| 16 | `2025-12-09 19:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/3.6` | **SL** | **-1.07R** | `+0.66R` | `-1.05R` | `- / 7b` |
| 17 | `2025-12-10 22:55` | SELL | **A** | `LDNC/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.0` | **SL** | **-1.05R** | `+0.00R` | `-1.03R` | `- / 7b` |
| 18 | `2025-12-15 11:30` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+BE** | **+1.44R** | `+3.90R` | `-0.32R` | `17b / 118b` |
| 19 | `2025-12-19 21:25` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/2.8` | **SL** | **-1.07R** | `+0.25R` | `-1.05R` | `- / 2b` |
| 20 | `2026-01-22 16:20` | BUY | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `FVG50` | `2.6/3.1` | **SL** | **-1.07R** | `+0.29R` | `-1.05R` | `- / 2b` |
| 21 | `2026-02-16 10:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->IRL` | `tCISD` | `2.5/4.0` | **TP1+TP2** | **+3.20R** | `+3.96R` | `-0.74R` | `7b / 22b` |
| 22 | `2026-02-18 14:10` | BUY | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.0/2.5` | **SL** | **-1.08R** | `+1.08R` | `-1.05R` | `- / 9b` |
| 23 | `2026-02-20 09:30` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.06R** | `+2.22R` | `-1.04R` | `- / 40b` |
| 24 | `2026-02-24 11:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/3.8` | **TP1+TP2** | **+3.31R** | `+3.69R` | `-0.66R` | `116b / 119b` |
| 25 | `2026-02-26 09:55` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/4.0` | **SL** | **-1.04R** | `+0.18R` | `-1.03R` | `- / 14b` |
| 26 | `2026-02-26 15:50` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->IRL` | `tCISD` | `2.6/4.0` | **TP1+TP2** | **+3.24R** | `+3.96R` | `-0.88R` | `68b / 68b` |
| 27 | `2026-03-04 15:55` | BUY | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `iFVG` | `2.1/2.8` | **SL** | **-1.02R** | `+1.79R` | `-1.01R` | `- / 70b` |
| 28 | `2026-03-17 07:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.3` | **SL** | **-1.08R** | `+2.35R` | `-1.06R` | `- / 16b` |
| 29 | `2026-03-19 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.9` | **SL** | **-1.04R** | `+0.00R` | `-1.03R` | `- / 2b` |
| 30 | `2026-03-20 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/3.8` | **TP1+TP2** | **+2.94R** | `+3.73R` | `-0.48R` | `7b / 25b` |
| 31 | `2026-03-25 15:00` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.0` | **SL** | **-1.03R** | `+0.09R` | `-1.02R` | `- / 3b` |
| 32 | `2026-03-27 20:25` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.31R** | `+3.65R` | `-0.86R` | `7b / 8b` |
| 33 | `2026-04-17 07:55` | BUY | **A** | `ASIA` | `NONE` | `ERL->IRL` | `FVG50` | `2.8/3.4` | **SL** | **-1.05R** | `+0.19R` | `-1.04R` | `- / 2b` |
| 34 | `2026-04-21 14:05` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 1b` |
| 35 | `2026-04-21 20:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.3` | **SL** | **-1.01R** | `+0.16R` | `-1.00R` | `- / 8b` |
| 36 | `2026-04-24 07:45` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.06R** | `+1.94R` | `-1.05R` | `- / 11b` |
| 37 | `2026-05-05 07:35` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.06R** | `+0.18R` | `-1.04R` | `- / 3b` |
| 38 | `2026-05-07 08:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.00R` | `-1.05R` | `- / 1b` |
| 39 | `2026-05-29 09:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.03R** | `+1.18R` | `-1.02R` | `- / 48b` |
| 40 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.3/3.2` | **SL** | **-1.03R** | `+0.00R` | `-1.02R` | `- / 4b` |
| 41 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.5` | **TP1+TP2** | **+2.97R** | `+3.48R` | `-0.89R` | `26b / 30b` |
| 42 | `2026-06-29 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->IRL` | `FVG50` | `2.1/4.0` | **SL** | **-1.03R** | `+1.73R` | `-1.02R` | `- / 46b` |
| 43 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/4.0` | **SL** | **-1.06R** | `+0.89R` | `-1.04R` | `- / 7b` |
| 44 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.33R** | `+3.70R` | `-0.85R` | `147b / 182b` |
| 45 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.80R** | `+3.11R` | `-0.58R` | `78b / 78b` |
| 46 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.8` | **TP1+TP2** | **+3.39R** | `+3.82R` | `-0.20R` | `81b / 85b` |
| 47 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.5` | **TP1+TP2** | **+3.09R** | `+3.42R` | `-0.51R` | `35b / 38b` |
| 48 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.7` | **TP1+BE** | **+1.13R** | `+2.96R` | `-0.39R` | `7b / 10b` |
| 49 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.45R** | `+3.97R` | `-0.27R` | `14b / 19b` |
| 50 | `2026-09-18 19:35` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+BE** | **+1.03R** | `+2.94R` | `-0.25R` | `15b / 46b` |
| 51 | `2026-10-08 18:35` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.09R** | `+2.77R` | `-1.07R` | `- / 15b` |
| 52 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/4.0` | **SL** | **-1.02R** | `+0.38R` | `-1.01R` | `- / 15b` |
| 53 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `FVG50` | `2.7/4.0` | **TP1+BE** | **+1.29R** | `+2.66R` | `-0.29R` | `18b / 40b` |
| 54 | `2026-11-04 09:30` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `2.9/3.8` | **TP1+TP2** | **+3.35R** | `+3.80R` | `-0.73R` | `36b / 37b` |
| 55 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.66R** | `+3.29R` | `-0.88R` | `0b / 1b` |
| 56 | `2026-11-16 17:00` | SELL | **S** | `LDN` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.45R` | `-1.05R` | `- / 3b` |
| 57 | `2026-12-07 11:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `2.8/3.4` | **SL** | **-1.03R** | `+1.32R` | `-1.02R` | `- / 49b` |
| 58 | `2026-12-08 15:00` | SELL | **S** | `LDN` | `MANIP` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.46R** | `+3.98R` | `-0.43R` | `64b / 65b` |
| 59 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.9` | **TP1+TP2** | **+3.00R** | `+3.92R` | `-0.63R` | `15b / 22b` |
| 60 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.2` | **SL** | **-1.05R** | `+0.27R` | `-1.04R` | `- / 6b` |
| 61 | `2026-12-18 15:55` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.4/3.5` | **TP1+TP2** | **+2.90R** | `+3.44R` | `-0.04R` | `2b / 15b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-06** | 1 | 100.0% (1/1) | 100.0% | +2.66R | +2.66R | 99.90 | 3.00R | 26.0 |
| **2025-07** | 3 | 0.0% (0/3) | 0.0% | -3.18R | -1.06R | 0.00 | 0.98R | 92.7 |
| **2025-08** | 5 | 40.0% (2/5) | 40.0% | +2.14R | +0.43R | 1.65 | 1.47R | 59.2 |
| **2025-09** | 1 | 0.0% (0/1) | 0.0% | -1.06R | -1.06R | 0.00 | 0.00R | 5.0 |
| **2025-10** | 2 | 0.0% (0/2) | 0.0% | -2.10R | -1.05R | 0.00 | 0.00R | 3.5 |
| **2025-11** | 3 | 0.0% (0/3) | 0.0% | -3.15R | -1.05R | 0.00 | 1.04R | 8.3 |
| **2025-12** | 4 | 25.0% (1/4) | 0.0% | -1.75R | -0.44R | 0.45 | 1.20R | 33.5 |
| **2026-01** | 1 | 0.0% (0/1) | 0.0% | -1.07R | -1.07R | 0.00 | 0.29R | 2.0 |
| **2026-02** | 6 | 50.0% (3/6) | 50.0% | +6.56R | +1.09R | 3.07 | 2.51R | 45.3 |
| **2026-03** | 6 | 33.3% (2/6) | 33.3% | +2.09R | +0.35R | 1.50 | 1.94R | 20.7 |
| **2026-04** | 4 | 0.0% (0/4) | 0.0% | -4.21R | -1.05R | 0.00 | 0.57R | 5.5 |
| **2026-05** | 3 | 0.0% (0/3) | 0.0% | -3.15R | -1.05R | 0.00 | 0.46R | 17.3 |
| **2026-06** | 3 | 33.3% (1/3) | 33.3% | +0.91R | +0.30R | 1.44 | 1.73R | 26.7 |
| **2026-07** | 4 | 75.0% (3/4) | 75.0% | +8.47R | +2.12R | 9.01 | 2.88R | 88.0 |
| **2026-08** | 2 | 100.0% (2/2) | 50.0% | +4.23R | +2.11R | 99.90 | 3.19R | 24.0 |
| **2026-09** | 2 | 100.0% (2/2) | 50.0% | +4.48R | +2.24R | 99.90 | 3.46R | 32.5 |
| **2026-10** | 3 | 33.3% (1/3) | 0.0% | -0.83R | -0.28R | 0.61 | 1.94R | 23.3 |
| **2026-11** | 3 | 66.7% (2/3) | 66.7% | +4.95R | +1.65R | 5.64 | 2.51R | 13.7 |
| **2026-12** | 5 | 60.0% (3/5) | 60.0% | +7.28R | +1.46R | 4.50 | 2.58R | 31.4 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Core (LDN + LDN/SB + NY-AM)** | 31 | 45.2% (14/31) | 35.5% | +18.78R | +0.61R | 2.04 | 1.83R | 25.6 |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 30 | 30.0% (9/30) | 26.7% | +4.47R | +0.15R | 1.20 | 1.72R | 42.1 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 27 | 29.6% (8/27) | 25.9% | +4.05R | +0.15R | 1.20 | 1.76R | 28.8 |
| **LDN** | 19 | 42.1% (8/19) | 31.6% | +8.86R | +0.47R | 1.76 | 1.68R | 45.0 |
| **NY** | 15 | 46.7% (7/15) | 40.0% | +10.34R | +0.69R | 2.22 | 1.92R | 28.3 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 27 | 29.6% (8/27) | 25.9% | +4.05R | +0.15R | 1.20 | 1.76R | 28.8 |
| **NY-AM** | 15 | 46.7% (7/15) | 40.0% | +10.34R | +0.69R | 2.22 | 1.92R | 28.3 |
| **LDN/SB** | 9 | 33.3% (3/9) | 22.2% | +0.85R | +0.09R | 1.13 | 1.41R | 20.2 |
| **LDN** | 7 | 57.1% (4/7) | 42.9% | +7.59R | +1.08R | 3.35 | 2.15R | 26.7 |
| **LDNC/SB** | 2 | 0.0% (0/2) | 0.0% | -2.08R | -1.04R | 0.00 | 0.62R | 124.5 |
| **LDNC** | 1 | 100.0% (1/1) | 100.0% | +2.51R | +2.51R | 99.90 | 2.79R | 237.0 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 54 | 33.3% (18/54) | 27.8% | +11.69R | +0.22R | 1.31 | 1.65R | 34.2 |
| **MANIP** | 7 | 71.4% (5/7) | 57.1% | +11.57R | +1.65R | 6.52 | 2.71R | 30.0 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 58 | 37.9% (22/58) | 31.0% | +21.89R | +0.38R | 1.58 | 1.77R | 33.4 |
| **Rank S** | 3 | 33.3% (1/3) | 33.3% | +1.37R | +0.46R | 1.65 | 1.92R | 39.0 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 36 | 41.7% (15/36) | 36.1% | +19.75R | +0.55R | 1.89 | 1.80R | 24.6 |
| **FVG50** | 24 | 33.3% (8/24) | 25.0% | +4.52R | +0.19R | 1.27 | 1.73R | 45.8 |
| **iFVG** | 1 | 0.0% (0/1) | 0.0% | -1.02R | -1.02R | 0.00 | 1.79R | 70.0 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 45 | 33.3% (15/45) | 26.7% | +8.52R | +0.19R | 1.27 | 1.62R | 32.0 |
| **ERL->IRL** | 6 | 50.0% (3/6) | 50.0% | +5.99R | +1.00R | 2.85 | 2.23R | 24.7 |
| **IRL->IRL** | 5 | 60.0% (3/5) | 60.0% | +7.68R | +1.54R | 4.73 | 2.66R | 29.6 |
| **ERL->ERL** | 3 | 0.0% (0/3) | 0.0% | -3.12R | -1.04R | 0.00 | 0.84R | 88.0 |
| **NO_NARR** | 2 | 100.0% (2/2) | 50.0% | +4.18R | +2.09R | 99.90 | 3.05R | 27.5 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 35 | 42.9% (15/35) | 34.3% | +19.30R | +0.55R | 1.91 | 1.83R | 35.7 |
| **BUY** | 26 | 30.8% (8/26) | 26.9% | +3.95R | +0.15R | 1.21 | 1.70R | 31.1 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 61 | 37.7% (23/61) | 31.1% | +23.26R | +0.38R | 1.58 | 1.77R | 33.7 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 61 | 37.7% (23/61) | 31.1% | +23.26R | +0.38R | 1.58 | 1.77R | 33.7 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +23.26R | +0.38R | 1.58 | `0.00R` |
| **Cap TP2 <= 3.5R** | +23.21R | +0.38R | 1.58 | `-0.04R` |
| **Cap TP2 <= 4.0R** | +23.26R | +0.38R | 1.58 | `+0.01R` |
| **Cap TP2 <= 4.5R** | +23.26R | +0.38R | 1.58 | `+0.01R` |
| **Cap TP2 <= 5.0R** | +23.26R | +0.38R | 1.58 | `+0.01R` |

## 6. Data Integrity & Structural Alerts

- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `9` chunk lama (`01_2025-06-09_to_2025-08-02.xlsx, 02_2025-08-04_to_2025-09-27.xlsx, 03_2025-09-29_to_2025-11-22.xlsx, 04_2025-11-24_to_2026-01-17.xlsx, 05_2026-01-19_to_2026-03-14.xlsx, 06_2026-03-16_to_2026-05-09.xlsx, 07_2026-05-11_to_2026-07-04.xlsx, 08_2026-07-06_to_2026-08-29.xlsx, 09_2026-08-31_to_2026-10-24.xlsx`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT.
