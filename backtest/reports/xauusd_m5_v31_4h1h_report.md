# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 02:14`
- **Source Chunks**: 8 file(s) (`2025-09-29_to_2025-11-22_xauusd_m5_v31_4h1h.xlsx, 2025-11-24_to_2026-01-17_xauusd_m5_v31_4h1h.xlsx, 2026-01-19_to_2026-03-14_xauusd_m5_v31_4h1h.xlsx, 2026-03-16_to_2026-05-09_xauusd_m5_v31_4h1h.xlsx, 2026-05-11_to_2026-07-04_xauusd_m5_v31_4h1h.xlsx, 2026-07-06_to_2026-08-29_xauusd_m5_v31_4h1h.xlsx, 2026-08-31_to_2026-10-24_xauusd_m5_v31_4h1h.xlsx, 2026-10-26_to_2026-12-19_xauusd_m5_v31_4h1h.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2025-10-01 21:45` → `2026-12-18 17:10` (~`443` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`FX:XAGUSD` / `TVC:DXY`) | Commission=`0` | Slippage=`0 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 59`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **59** | 16 TP2 / 6 TP1+BE / 37 SL |
| **Win Rate (TP1+ / Full TP2)** | **37.3% / 27.1%** | 22/59 mencapai TP1+, 16/59 penuh ke TP2 |
| **Net Return (R / USD)** | **+20.10R** (`$2,009.71`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.34R** | Payoff Ratio `2.60×` |
| **Profit Factor** | **1.54** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-10.47R** | Return/MaxDD `1.92×`, Max Loss Streak `9` |
| **Trade Frequency & Max Dry Spell** | **0.93 / minggu** | Jeda terpanjang tanpa trade: `27` hari |
| **Avg / Median Holding Time** | **24.9b (2.1j) / 12b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **49.0b vs 10.6b** | Winner rata-rata `4.1j`, Loser `0.9j` |

## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)

| Skenario Biaya | Asumsi Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Export (0×)** | `-0.00R` | +20.10R | +0.34R | 1.54 | -10.47R |
| **Realistic 1.0× (Gold CFD ~0.10R)** | `-0.10R` | +14.20R | +0.24R | 1.35 | -13.06R |
| **Stress 1.5× (~0.15R)** | `-0.15R` | +11.25R | +0.19R | 1.26 | -14.71R |
| **Heavy Stress 2.0× (~0.20R)** | `-0.20R` | +8.30R | +0.14R | 1.19 | -16.38R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2025-10-01 21:45` | BUY | **A** | `LDNC/SB` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 0b` |
| 2 | `2025-10-02 14:05` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-0.99R** | `+0.00R` | `-0.99R` | `- / 2b` |
| 3 | `2025-10-09 08:50` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `2.1/3.8` | **SL** | **-0.99R** | `+0.00R` | `-0.99R` | `- / 5b` |
| 4 | `2025-11-06 08:20` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.9/3.6` | **SL** | **-1.00R** | `+0.71R` | `-1.00R` | `- / 8b` |
| 5 | `2025-11-21 12:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+1.80R` | `-1.00R` | `- / 12b` |
| 6 | `2025-12-09 19:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/3.7` | **SL** | **-1.00R** | `+0.69R` | `-1.00R` | `- / 7b` |
| 7 | `2025-12-10 22:55` | SELL | **A** | `LDNC/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/2.9` | **SL** | **-0.99R** | `+0.00R` | `-0.99R` | `- / 7b` |
| 8 | `2025-12-12 09:45` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.00R** | `+1.47R` | `-1.00R` | `- / 17b` |
| 9 | `2025-12-15 11:30` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+BE** | **+1.49R** | `+3.92R` | `-0.30R` | `17b / 118b` |
| 10 | `2025-12-19 15:15` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.91R` | `-1.00R` | `- / 5b` |
| 11 | `2025-12-19 21:25` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/2.8` | **SL** | **-1.00R** | `+0.26R` | `-1.00R` | `- / 2b` |
| 12 | `2026-01-09 11:55` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.4` | **SL** | **-1.00R** | `+2.08R` | `-1.00R` | `- / 7b` |
| 13 | `2026-01-22 16:20` | BUY | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `FVG50` | `2.5/3.1` | **SL** | **-0.99R** | `+0.31R` | `-0.99R` | `- / 2b` |
| 14 | `2026-02-16 10:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->IRL` | `tCISD` | `2.3/4.0` | **TP1+TP2** | **+3.15R** | `+3.98R` | `-0.66R` | `7b / 22b` |
| 15 | `2026-02-20 09:30` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-0.99R** | `+2.13R` | `-0.99R` | `- / 41b` |
| 16 | `2026-02-24 11:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/3.7` | **TP1+TP2** | **+3.30R** | `+3.62R` | `-0.64R` | `116b / 119b` |
| 17 | `2026-02-26 09:55` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/4.0` | **SL** | **-0.99R** | `+0.18R` | `-0.99R` | `- / 14b` |
| 18 | `2026-02-26 15:50` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->IRL` | `tCISD` | `2.5/4.0` | **TP1+TP2** | **+3.21R** | `+3.96R` | `-0.83R` | `68b / 68b` |
| 19 | `2026-03-12 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.00R** | `+0.31R` | `-1.00R` | `- / 1b` |
| 20 | `2026-03-17 07:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.00R** | `+2.31R` | `-1.00R` | `- / 16b` |
| 21 | `2026-03-19 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **SL** | **-0.99R** | `+0.00R` | `-0.99R` | `- / 2b` |
| 22 | `2026-03-20 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.6` | **TP1+TP2** | **+2.85R** | `+3.59R` | `-0.46R` | `7b / 25b` |
| 23 | `2026-03-25 15:00` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **SL** | **-1.00R** | `+0.10R` | `-1.00R` | `- / 3b` |
| 24 | `2026-03-27 20:25` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.8/3.5` | **TP1+TP2** | **+3.16R** | `+3.47R` | `-0.80R` | `7b / 8b` |
| 25 | `2026-04-16 19:05` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 1b` |
| 26 | `2026-04-17 07:55` | BUY | **A** | `ASIA` | `NONE` | `ERL->IRL` | `FVG50` | `2.8/3.4` | **SL** | **-1.00R** | `+0.21R` | `-1.00R` | `- / 2b` |
| 27 | `2026-04-21 14:05` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 1b` |
| 28 | `2026-04-21 20:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.00R** | `+0.16R` | `-1.00R` | `- / 9b` |
| 29 | `2026-04-24 07:45` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.00R** | `+1.91R` | `-1.00R` | `- / 18b` |
| 30 | `2026-05-05 07:35` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.20R` | `-1.00R` | `- / 3b` |
| 31 | `2026-05-07 08:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 1b` |
| 32 | `2026-05-29 09:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+1.18R` | `-1.00R` | `- / 48b` |
| 33 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.2/3.1` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 4b` |
| 34 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.3` | **TP1+TP2** | **+2.87R** | `+3.33R` | `-0.83R` | `26b / 30b` |
| 35 | `2026-06-29 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+1.68R` | `-1.00R` | `- / 52b` |
| 36 | `2026-07-02 09:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.12R` | `-1.00R` | `- / 1b` |
| 37 | `2026-07-06 22:10` | BUY | **A** | `LDNC` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **TP1+BE** | **+1.11R** | `+2.56R` | `-0.62R` | `3b / 12b` |
| 38 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/4.0` | **SL** | **-1.00R** | `+0.90R` | `-1.00R` | `- / 7b` |
| 39 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.33R** | `+3.65R` | `-0.83R` | `147b / 182b` |
| 40 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.76R** | `+3.04R` | `-0.56R` | `78b / 78b` |
| 41 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.8` | **TP1+TP2** | **+3.38R** | `+3.77R` | `-0.19R` | `81b / 85b` |
| 42 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.4` | **TP1+TP2** | **+3.10R** | `+3.41R` | `-0.49R` | `35b / 38b` |
| 43 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.5` | **TP1+BE** | **+1.14R** | `+2.85R` | `-0.35R` | `7b / 10b` |
| 44 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.49R** | `+3.99R` | `-0.23R` | `14b / 19b` |
| 45 | `2026-09-18 19:35` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.7` | **TP1+BE** | **+1.04R** | `+2.86R` | `-0.23R` | `15b / 46b` |
| 46 | `2026-10-08 07:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/2.6` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 0b` |
| 47 | `2026-10-08 18:35` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+2.76R` | `-1.00R` | `- / 15b` |
| 48 | `2026-10-12 22:55` | BUY | **A** | `LDNC` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.42R` | `-1.00R` | `- / 6b` |
| 49 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/4.0` | **SL** | **-0.99R** | `+0.38R` | `-0.99R` | `- / 15b` |
| 50 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `FVG50` | `2.6/4.0` | **TP1+BE** | **+1.31R** | `+2.63R` | `-0.26R` | `18b / 40b` |
| 51 | `2026-11-04 09:30` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `2.8/3.7` | **TP1+TP2** | **+3.25R** | `+3.67R` | `-0.70R` | `36b / 37b` |
| 52 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.69R** | `+3.30R` | `-0.85R` | `0b / 1b` |
| 53 | `2026-11-16 17:00` | SELL | **S** | `LDN` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.00R** | `+0.46R` | `-1.00R` | `- / 3b` |
| 54 | `2026-11-17 15:45` | SELL | **A** | `LDN/SB` | `SS` | `NO_NARR` | `tCISD` | `2.0/3.4` | **TP1+BE** | **+1.00R** | `+2.23R` | `-0.39R` | `18b / 36b` |
| 55 | `2026-12-07 11:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `2.7/3.2` | **SL** | **-1.00R** | `+1.28R` | `-1.00R` | `- / 49b` |
| 56 | `2026-12-08 15:00` | SELL | **S** | `LDN` | `MANIP` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.49R** | `+3.98R` | `-0.40R` | `64b / 66b` |
| 57 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+TP2** | **+2.96R** | `+3.83R` | `-0.59R` | `15b / 22b` |
| 58 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.1` | **SL** | **-1.00R** | `+0.27R` | `-1.00R` | `- / 6b` |
| 59 | `2026-12-18 15:55` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.4/3.5` | **TP1+TP2** | **+2.93R** | `+3.46R` | `-0.02R` | `2b / 15b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-10** | 3 | 0.0% (0/3) | 0.0% | -2.98R | -0.99R | 0.00 | 0.00R | 2.3 |
| **2025-11** | 2 | 0.0% (0/2) | 0.0% | -2.00R | -1.00R | 0.00 | 1.26R | 10.0 |
| **2025-12** | 6 | 16.7% (1/6) | 0.0% | -3.50R | -0.58R | 0.30 | 1.21R | 26.0 |
| **2026-01** | 2 | 0.0% (0/2) | 0.0% | -1.99R | -1.00R | 0.00 | 1.20R | 4.5 |
| **2026-02** | 5 | 60.0% (3/5) | 60.0% | +7.68R | +1.54R | 4.86 | 2.78R | 52.8 |
| **2026-03** | 6 | 33.3% (2/6) | 33.3% | +2.02R | +0.34R | 1.51 | 1.63R | 9.2 |
| **2026-04** | 5 | 0.0% (0/5) | 0.0% | -4.99R | -1.00R | 0.00 | 0.46R | 6.2 |
| **2026-05** | 3 | 0.0% (0/3) | 0.0% | -3.00R | -1.00R | 0.00 | 0.46R | 17.3 |
| **2026-06** | 3 | 33.3% (1/3) | 33.3% | +0.87R | +0.29R | 1.43 | 1.67R | 28.7 |
| **2026-07** | 6 | 66.7% (4/6) | 50.0% | +8.58R | +1.43R | 5.30 | 2.34R | 60.8 |
| **2026-08** | 2 | 100.0% (2/2) | 50.0% | +4.24R | +2.12R | 99.90 | 3.13R | 24.0 |
| **2026-09** | 2 | 100.0% (2/2) | 50.0% | +4.53R | +2.26R | 99.90 | 3.42R | 32.5 |
| **2026-10** | 5 | 20.0% (1/5) | 0.0% | -2.69R | -0.54R | 0.33 | 1.24R | 15.2 |
| **2026-11** | 4 | 75.0% (3/4) | 50.0% | +5.95R | +1.49R | 6.97 | 2.42R | 19.2 |
| **2026-12** | 5 | 60.0% (3/5) | 60.0% | +7.39R | +1.48R | 4.71 | 2.56R | 31.6 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 31 | 25.8% (8/31) | 19.4% | -0.92R | -0.03R | 0.96 | 1.55R | 24.8 |
| **Core (LDN + LDN/SB + NY-AM)** | 28 | 50.0% (14/28) | 35.7% | +21.02R | +0.75R | 2.51 | 1.87R | 25.0 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 27 | 25.9% (7/27) | 22.2% | +0.96R | +0.04R | 1.05 | 1.67R | 27.5 |
| **LDN** | 18 | 50.0% (9/18) | 27.8% | +11.18R | +0.62R | 2.25 | 1.70R | 19.1 |
| **NY** | 14 | 42.9% (6/14) | 35.7% | +7.96R | +0.57R | 2.00 | 1.76R | 27.3 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 27 | 25.9% (7/27) | 22.2% | +0.96R | +0.04R | 1.05 | 1.67R | 27.5 |
| **NY-AM** | 14 | 42.9% (6/14) | 35.7% | +7.96R | +0.57R | 2.00 | 1.76R | 27.3 |
| **LDN** | 7 | 57.1% (4/7) | 42.9% | +7.77R | +1.11R | 3.60 | 2.10R | 26.3 |
| **LDN/SB** | 7 | 57.1% (4/7) | 28.6% | +5.29R | +0.76R | 2.77 | 1.85R | 19.3 |
| **LDNC** | 2 | 50.0% (1/2) | 0.0% | +0.11R | +0.05R | 1.11 | 1.49R | 9.0 |
| **LDNC/SB** | 2 | 0.0% (0/2) | 0.0% | -1.99R | -1.00R | 0.00 | 0.00R | 3.5 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 51 | 31.4% (16/51) | 23.5% | +7.42R | +0.15R | 1.21 | 1.55R | 24.0 |
| **MANIP** | 7 | 71.4% (5/7) | 57.1% | +11.67R | +1.67R | 6.85 | 2.68R | 30.1 |
| **SS** | 1 | 100.0% (1/1) | 0.0% | +1.00R | +1.00R | 99.90 | 2.23R | 36.0 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 56 | 37.5% (21/56) | 26.8% | +18.60R | +0.33R | 1.53 | 1.69R | 24.1 |
| **Rank S** | 3 | 33.3% (1/3) | 33.3% | +1.49R | +0.50R | 1.75 | 1.91R | 39.3 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 35 | 45.7% (16/35) | 34.3% | +21.73R | +0.62R | 2.15 | 1.85R | 24.5 |
| **FVG50** | 24 | 25.0% (6/24) | 16.7% | -1.63R | -0.07R | 0.91 | 1.48R | 25.5 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 44 | 31.8% (14/44) | 22.7% | +5.73R | +0.13R | 1.19 | 1.53R | 24.5 |
| **ERL->IRL** | 5 | 40.0% (2/5) | 40.0% | +3.60R | +0.72R | 2.20 | 2.07R | 24.6 |
| **IRL->IRL** | 5 | 60.0% (3/5) | 60.0% | +7.53R | +1.51R | 4.77 | 2.62R | 30.8 |
| **NO_NARR** | 3 | 100.0% (3/3) | 33.3% | +5.24R | +1.75R | 99.90 | 2.77R | 30.3 |
| **ERL->ERL** | 2 | 0.0% (0/2) | 0.0% | -1.99R | -1.00R | 0.00 | 0.64R | 11.0 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 35 | 40.0% (14/35) | 28.6% | +15.00R | +0.43R | 1.72 | 1.75R | 28.5 |
| **BUY** | 24 | 33.3% (8/24) | 25.0% | +5.10R | +0.21R | 1.32 | 1.63R | 19.6 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 59 | 37.3% (22/59) | 27.1% | +20.10R | +0.34R | 1.54 | 1.70R | 24.9 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 59 | 37.3% (22/59) | 27.1% | +20.10R | +0.34R | 1.54 | 1.70R | 24.9 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +20.10R | +0.34R | 1.54 | `0.00R` |
| **Cap TP2 <= 3.5R** | +20.12R | +0.34R | 1.55 | `+0.02R` |
| **Cap TP2 <= 4.0R** | +20.02R | +0.34R | 1.54 | `-0.08R` |
| **Cap TP2 <= 4.5R** | +20.02R | +0.34R | 1.54 | `-0.08R` |
| **Cap TP2 <= 5.0R** | +20.02R | +0.34R | 1.54 | `-0.08R` |

## 6. Data Integrity & Structural Alerts

- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `7` chunk lama (`2025-09-29_to_2025-11-22_xauusd_m5_v31_4h1h.xlsx, 2025-11-24_to_2026-01-17_xauusd_m5_v31_4h1h.xlsx, 2026-01-19_to_2026-03-14_xauusd_m5_v31_4h1h.xlsx, 2026-03-16_to_2026-05-09_xauusd_m5_v31_4h1h.xlsx, 2026-05-11_to_2026-07-04_xauusd_m5_v31_4h1h.xlsx, 2026-07-06_to_2026-08-29_xauusd_m5_v31_4h1h.xlsx, 2026-08-31_to_2026-10-24_xauusd_m5_v31_4h1h.xlsx`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT.
- **Micro-SL Hazard (`SL < $3.00`)**: Ditemukan `3` setup dengan jarak SL sangat sempit (`< $3.00`, terkecil `$2.41`) dengan Win Rate `0/3` (`0%`). Perlu floor `min_sl_atr` agar limit `FVG50` tidak memasang SL seukuran spread.
