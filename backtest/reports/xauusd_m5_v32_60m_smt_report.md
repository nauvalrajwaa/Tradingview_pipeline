# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 10:14`
- **Source Chunks**: 5 file(s) (`01_2026-03-16_to_2026-05-09.xlsx, 02_2026-05-11_to_2026-07-04.xlsx, 03_2026-07-06_to_2026-08-29.xlsx, 04_2026-08-31_to_2026-10-24.xlsx, 05_2026-10-26_to_2026-12-19.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2026-03-17 07:05` → `2026-12-10 20:00` (~`269` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`FX:XAGUSD` / `TVC:DXY`) | Commission=`0.003` | Slippage=`20 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 41`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **41** | 13 TP2 / 5 TP1+BE / 23 SL |
| **Win Rate (TP1+ / Full TP2)** | **43.9% / 31.7%** | 18/41 mencapai TP1+, 13/41 penuh ke TP2 |
| **Net Return (R / USD)** | **+20.04R** (`$2,003.91`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.49R** | Payoff Ratio `2.32×` |
| **Profit Factor** | **1.82** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-8.56R** | Return/MaxDD `2.34×`, Max Loss Streak `8` |
| **Trade Frequency & Max Dry Spell** | **1.07 / minggu** | Jeda terpanjang tanpa trade: `22` hari |
| **Avg / Median Holding Time** | **24.3b (2.0j) / 15b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **41.8b vs 10.6b** | Winner rata-rata `3.5j`, Loser `0.9j` |

## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)

| Skenario Biaya | Asumsi Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Export (0×)** | `-0.00R` | +20.04R | +0.49R | 1.82 | -8.56R |
| **Realistic 1.0× (Gold CFD ~0.10R)** | `-0.10R` | +15.94R | +0.39R | 1.59 | -9.36R |
| **Stress 1.5× (~0.15R)** | `-0.15R` | +13.89R | +0.34R | 1.50 | -9.76R |
| **Heavy Stress 2.0× (~0.20R)** | `-0.20R` | +11.84R | +0.29R | 1.41 | -10.16R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2026-03-17 07:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.08R** | `+2.28R` | `-1.06R` | `- / 16b` |
| 2 | `2026-03-19 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **SL** | **-1.03R** | `+0.00R` | `-1.02R` | `- / 2b` |
| 3 | `2026-03-20 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.6` | **TP1+TP2** | **+2.83R** | `+3.59R` | `-0.46R` | `7b / 25b` |
| 4 | `2026-03-25 15:00` | SELL | **S** | `LDN/SB` | `MANIP` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **SL** | **-1.02R** | `+0.09R` | `-1.02R` | `- / 3b` |
| 5 | `2026-03-27 20:25` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.8/3.5` | **TP1+TP2** | **+3.14R** | `+3.46R` | `-0.81R` | `7b / 8b` |
| 6 | `2026-04-16 19:05` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.18R** | `+0.00R` | `-1.13R` | `- / 1b` |
| 7 | `2026-04-17 07:55` | BUY | **A** | `ASIA` | `NONE` | `ERL->IRL` | `FVG50` | `2.8/3.4` | **SL** | **-1.06R** | `+0.19R` | `-1.04R` | `- / 2b` |
| 8 | `2026-04-21 14:05` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 1b` |
| 9 | `2026-04-21 20:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.02R** | `+0.16R` | `-1.01R` | `- / 9b` |
| 10 | `2026-04-24 07:45` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.06R** | `+1.89R` | `-1.04R` | `- / 18b` |
| 11 | `2026-05-05 07:35` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.06R** | `+0.18R` | `-1.04R` | `- / 3b` |
| 12 | `2026-05-07 08:05` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.00R` | `-1.05R` | `- / 1b` |
| 13 | `2026-05-29 09:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.04R** | `+1.17R` | `-1.03R` | `- / 48b` |
| 14 | `2026-06-03 19:10` | SELL | **A** | `NY-AM` | `MANIP` | `NO_NARR` | `tCISD` | `2.0/2.5` | **TP1+TP2** | **+2.24R** | `+2.50R` | `-0.82R` | `18b / 18b` |
| 15 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.2/3.1` | **SL** | **-1.02R** | `+0.00R` | `-1.02R` | `- / 4b` |
| 16 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `MANIP` | `IRL->ERL` | `tCISD` | `2.4/3.3` | **TP1+TP2** | **+2.83R** | `+3.32R` | `-0.84R` | `26b / 30b` |
| 17 | `2026-07-02 09:10` | SELL | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.11R** | `+0.09R` | `-1.08R` | `- / 1b` |
| 18 | `2026-07-06 22:10` | BUY | **A** | `LDNC` | `MANIP` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **TP1+BE** | **+1.03R** | `+2.53R` | `-0.65R` | `3b / 12b` |
| 19 | `2026-07-07 15:00` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.1/2.7` | **SL** | **-1.06R** | `+0.00R` | `-1.04R` | `- / 2b` |
| 20 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/4.0` | **SL** | **-1.06R** | `+0.89R` | `-1.04R` | `- / 7b` |
| 21 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.31R** | `+3.64R` | `-0.84R` | `147b / 182b` |
| 22 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.74R** | `+3.03R` | `-0.57R` | `78b / 78b` |
| 23 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.8` | **TP1+TP2** | **+3.35R** | `+3.75R` | `-0.20R` | `81b / 85b` |
| 24 | `2026-08-11 09:50` | BUY | **A** | `ASIA` | `MANIP` | `NO_NARR` | `FVG50` | `3.0/3.9` | **SL** | **-1.01R** | `+0.55R` | `-1.00R` | `- / 31b` |
| 25 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.4` | **TP1+TP2** | **+3.07R** | `+3.39R` | `-0.51R` | `35b / 38b` |
| 26 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.5` | **TP1+BE** | **+1.08R** | `+2.83R` | `-0.38R` | `7b / 10b` |
| 27 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.44R** | `+3.96R` | `-0.26R` | `14b / 19b` |
| 28 | `2026-09-18 19:35` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.7` | **TP1+BE** | **+1.01R** | `+2.85R` | `-0.24R` | `15b / 46b` |
| 29 | `2026-10-08 07:10` | SELL | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/2.6` | **SL** | **-1.12R** | `+0.00R` | `-1.09R` | `- / 0b` |
| 30 | `2026-10-08 18:35` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.09R** | `+2.73R` | `-1.07R` | `- / 15b` |
| 31 | `2026-10-12 22:55` | BUY | **A** | `LDNC` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.16R** | `+0.38R` | `-1.12R` | `- / 6b` |
| 32 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/4.0` | **SL** | **-1.02R** | `+0.37R` | `-1.01R` | `- / 15b` |
| 33 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `FVG50` | `2.6/4.0` | **TP1+BE** | **+1.25R** | `+2.61R` | `-0.28R` | `18b / 40b` |
| 34 | `2026-11-04 09:30` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `2.8/3.7` | **TP1+TP2** | **+3.23R** | `+3.66R` | `-0.70R` | `36b / 37b` |
| 35 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.65R** | `+3.28R` | `-0.87R` | `0b / 1b` |
| 36 | `2026-11-16 17:00` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.44R` | `-1.05R` | `- / 3b` |
| 37 | `2026-11-17 15:45` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.0/3.4` | **TP1+BE** | **+0.96R** | `+2.22R` | `-0.40R` | `18b / 36b` |
| 38 | `2026-12-07 11:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.7/3.2` | **SL** | **-1.03R** | `+1.27R` | `-1.02R` | `- / 49b` |
| 39 | `2026-12-08 15:00` | SELL | **S** | `LDN` | `MANIP` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.45R** | `+3.97R` | `-0.42R` | `64b / 66b` |
| 40 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+TP2** | **+2.92R** | `+3.81R` | `-0.61R` | `15b / 22b` |
| 41 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.1` | **SL** | **-1.04R** | `+0.26R` | `-1.03R` | `- / 6b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-03** | 5 | 40.0% (2/5) | 40.0% | +2.84R | +0.57R | 1.91 | 1.88R | 10.8 |
| **2026-04** | 5 | 0.0% (0/5) | 0.0% | -5.40R | -1.08R | 0.00 | 0.45R | 6.2 |
| **2026-05** | 3 | 0.0% (0/3) | 0.0% | -3.16R | -1.05R | 0.00 | 0.45R | 17.3 |
| **2026-06** | 3 | 66.7% (2/3) | 66.7% | +4.05R | +1.35R | 4.95 | 1.94R | 17.3 |
| **2026-07** | 7 | 57.1% (4/7) | 42.9% | +7.20R | +1.03R | 3.23 | 1.99R | 52.4 |
| **2026-08** | 3 | 66.7% (2/3) | 33.3% | +3.14R | +1.05R | 4.11 | 2.26R | 26.3 |
| **2026-09** | 2 | 100.0% (2/2) | 50.0% | +4.45R | +2.22R | 99.90 | 3.41R | 32.5 |
| **2026-10** | 5 | 20.0% (1/5) | 0.0% | -3.15R | -0.63R | 0.29 | 1.22R | 15.2 |
| **2026-11** | 4 | 75.0% (3/4) | 50.0% | +5.78R | +1.45R | 6.41 | 2.40R | 19.2 |
| **2026-12** | 4 | 50.0% (2/4) | 50.0% | +4.30R | +1.08R | 3.07 | 2.33R | 35.8 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Core (LDN + LDN/SB + NY-AM)** | 22 | 59.1% (13/22) | 40.9% | +21.06R | +0.96R | 3.20 | 2.03R | 28.1 |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 19 | 26.3% (5/19) | 21.1% | -1.03R | -0.05R | 0.93 | 1.41R | 19.8 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 17 | 23.5% (4/17) | 23.5% | -0.89R | -0.05R | 0.94 | 1.40R | 21.1 |
| **LDN** | 12 | 58.3% (7/12) | 25.0% | +8.29R | +0.69R | 2.54 | 1.81R | 20.6 |
| **NY** | 12 | 58.3% (7/12) | 50.0% | +12.64R | +1.05R | 3.36 | 2.14R | 32.5 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 17 | 23.5% (4/17) | 23.5% | -0.89R | -0.05R | 0.94 | 1.40R | 21.1 |
| **NY-AM** | 12 | 58.3% (7/12) | 50.0% | +12.64R | +1.05R | 3.36 | 2.14R | 32.5 |
| **LDN** | 5 | 80.0% (4/5) | 60.0% | +9.54R | +1.91R | 9.94 | 2.75R | 35.4 |
| **LDN/SB** | 5 | 40.0% (2/5) | 0.0% | -1.12R | -0.22R | 0.65 | 1.03R | 10.4 |
| **LDNC** | 2 | 50.0% (1/2) | 0.0% | -0.13R | -0.07R | 0.89 | 1.45R | 9.0 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 25 | 44.0% (11/25) | 36.0% | +15.27R | +0.61R | 2.03 | 1.87R | 27.3 |
| **MANIP** | 16 | 43.8% (7/16) | 25.0% | +4.77R | +0.30R | 1.49 | 1.54R | 19.6 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 37 | 45.9% (17/37) | 32.4% | +19.71R | +0.53R | 1.92 | 1.79R | 23.7 |
| **Rank S** | 4 | 25.0% (1/4) | 25.0% | +0.33R | +0.08R | 1.11 | 1.31R | 29.5 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 27 | 51.9% (14/27) | 37.0% | +19.38R | +0.72R | 2.41 | 1.87R | 26.6 |
| **FVG50** | 14 | 28.6% (4/14) | 21.4% | +0.66R | +0.05R | 1.06 | 1.49R | 19.9 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 28 | 42.9% (12/28) | 32.1% | +13.24R | +0.47R | 1.77 | 1.73R | 25.5 |
| **NO_NARR** | 5 | 60.0% (3/5) | 20.0% | +2.39R | +0.48R | 2.16 | 1.58R | 25.4 |
| **ERL->IRL** | 4 | 50.0% (2/4) | 50.0% | +4.38R | +1.09R | 3.04 | 2.57R | 30.2 |
| **ERL->ERL** | 2 | 0.0% (0/2) | 0.0% | -2.08R | -1.04R | 0.00 | 0.63R | 11.0 |
| **IRL->IRL** | 2 | 50.0% (1/2) | 50.0% | +2.11R | +1.06R | 3.06 | 1.73R | 6.0 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 24 | 45.8% (11/24) | 29.2% | +11.43R | +0.48R | 1.83 | 1.68R | 29.0 |
| **BUY** | 17 | 41.2% (7/17) | 35.3% | +8.61R | +0.51R | 1.80 | 1.83R | 17.6 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 41 | 43.9% (18/41) | 31.7% | +20.04R | +0.49R | 1.82 | 1.74R | 24.3 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 41 | 43.9% (18/41) | 31.7% | +20.04R | +0.49R | 1.82 | 1.74R | 24.3 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +20.04R | +0.49R | 1.82 | `0.00R` |
| **Cap TP2 <= 3.5R** | +19.06R | +0.46R | 1.78 | `-0.98R` |
| **Cap TP2 <= 4.0R** | +20.02R | +0.49R | 1.82 | `-0.02R` |
| **Cap TP2 <= 4.5R** | +20.02R | +0.49R | 1.82 | `-0.02R` |
| **Cap TP2 <= 5.0R** | +20.02R | +0.49R | 1.82 | `-0.02R` |

## 6. Data Integrity & Structural Alerts

- **Micro-SL Hazard (`SL < $3.00`)**: Ditemukan `2` setup dengan jarak SL sangat sempit (`< $3.00`, terkecil `$2.69`) dengan Win Rate `0/2` (`0%`). Perlu floor `min_sl_atr` agar limit `FVG50` tidak memasang SL seukuran spread.
