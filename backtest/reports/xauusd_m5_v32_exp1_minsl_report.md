# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 10:30`
- **Source Chunks**: 5 file(s) (`01_2026-03-16_to_2026-05-09.xlsx, 02_2026-05-11_to_2026-07-04.xlsx, 03_2026-07-06_to_2026-08-29.xlsx, 04_2026-08-31_to_2026-10-24.xlsx, 05_2026-10-26_to_2026-12-19.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2026-03-17 07:05` → `2026-12-18 17:10` (~`277` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`FX:XAGUSD` / `TVC:DXY`) | Commission=`0.003` | Slippage=`20 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 39`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **39** | 14 TP2 / 5 TP1+BE / 20 SL |
| **Win Rate (TP1+ / Full TP2)** | **48.7% / 35.9%** | 19/39 mencapai TP1+, 14/39 penuh ke TP2 |
| **Net Return (R / USD)** | **+26.48R** (`$2,647.56`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.68R** | Payoff Ratio `2.38×` |
| **Profit Factor** | **2.26** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-7.38R** | Return/MaxDD `3.59×`, Max Loss Streak `7` |
| **Trade Frequency & Max Dry Spell** | **0.99 / minggu** | Jeda terpanjang tanpa trade: `22` hari |
| **Avg / Median Holding Time** | **27.1b (2.3j) / 16b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **40.4b vs 14.3b** | Winner rata-rata `3.4j`, Loser `1.2j` |

## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)

| Skenario Biaya | Asumsi Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Export (0×)** | `-0.00R` | +26.48R | +0.68R | 2.26 | -7.38R |
| **Realistic 1.0× (Gold CFD ~0.10R)** | `-0.10R` | +22.58R | +0.58R | 1.98 | -8.08R |
| **Stress 1.5× (~0.15R)** | `-0.15R` | +20.63R | +0.53R | 1.86 | -8.43R |
| **Heavy Stress 2.0× (~0.20R)** | `-0.20R` | +18.68R | +0.48R | 1.75 | -8.78R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2026-03-17 07:05` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.08R** | `+2.28R` | `-1.06R` | `- / 16b` |
| 2 | `2026-03-19 08:25` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **SL** | **-1.03R** | `+0.00R` | `-1.02R` | `- / 2b` |
| 3 | `2026-03-20 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.6` | **TP1+TP2** | **+2.83R** | `+3.59R` | `-0.46R` | `7b / 25b` |
| 4 | `2026-03-25 15:00` | SELL | **S** | `LDN/SB` | `MANIP` | `IRL->ERL` | `tCISD` | `2.3/2.9` | **SL** | **-1.02R** | `+0.09R` | `-1.02R` | `- / 3b` |
| 5 | `2026-03-27 20:25` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.8/3.5` | **TP1+TP2** | **+3.14R** | `+3.46R` | `-0.81R` | `7b / 8b` |
| 6 | `2026-04-17 07:55` | BUY | **A** | `ASIA` | `NONE` | `ERL->IRL` | `FVG50` | `2.8/3.4` | **SL** | **-1.06R** | `+0.19R` | `-1.04R` | `- / 2b` |
| 7 | `2026-04-21 14:05` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.08R** | `+0.00R` | `-1.06R` | `- / 1b` |
| 8 | `2026-04-21 20:55` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.6/3.2` | **SL** | **-1.02R** | `+0.16R` | `-1.01R` | `- / 9b` |
| 9 | `2026-04-24 07:45` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `3.0/4.0` | **SL** | **-1.06R** | `+1.89R` | `-1.04R` | `- / 18b` |
| 10 | `2026-05-05 07:35` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.06R** | `+0.18R` | `-1.04R` | `- / 3b` |
| 11 | `2026-05-07 08:05` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.00R` | `-1.05R` | `- / 1b` |
| 12 | `2026-05-29 09:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.04R** | `+1.17R` | `-1.03R` | `- / 48b` |
| 13 | `2026-06-03 19:10` | SELL | **A** | `NY-AM` | `MANIP` | `NO_NARR` | `tCISD` | `2.0/2.5` | **TP1+TP2** | **+2.24R** | `+2.50R` | `-0.82R` | `18b / 18b` |
| 14 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.2/3.1` | **SL** | **-1.02R** | `+0.00R` | `-1.02R` | `- / 4b` |
| 15 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `MANIP` | `IRL->ERL` | `tCISD` | `2.4/3.3` | **TP1+TP2** | **+2.83R** | `+3.32R` | `-0.84R` | `26b / 30b` |
| 16 | `2026-06-29 08:10` | BUY | **S** | `ASIA` | `MANIP` | `IRL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.04R** | `+1.67R` | `-1.03R` | `- / 52b` |
| 17 | `2026-07-06 22:10` | BUY | **A** | `LDNC` | `MANIP` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **TP1+BE** | **+1.03R** | `+2.53R` | `-0.65R` | `3b / 12b` |
| 18 | `2026-07-07 15:00` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.1/2.7` | **SL** | **-1.06R** | `+0.00R` | `-1.04R` | `- / 2b` |
| 19 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/4.0` | **SL** | **-1.06R** | `+0.89R` | `-1.04R` | `- / 7b` |
| 20 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.31R** | `+3.64R` | `-0.84R` | `147b / 182b` |
| 21 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.74R** | `+3.03R` | `-0.57R` | `78b / 78b` |
| 22 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.8` | **TP1+TP2** | **+3.35R** | `+3.75R` | `-0.20R` | `81b / 85b` |
| 23 | `2026-08-11 09:50` | BUY | **A** | `ASIA` | `MANIP` | `NO_NARR` | `FVG50` | `3.0/3.9` | **SL** | **-1.01R** | `+0.55R` | `-1.00R` | `- / 31b` |
| 24 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.4` | **TP1+TP2** | **+3.07R** | `+3.39R` | `-0.51R` | `35b / 38b` |
| 25 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.5` | **TP1+BE** | **+1.08R** | `+2.83R` | `-0.38R` | `7b / 10b` |
| 26 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.44R** | `+3.96R` | `-0.26R` | `14b / 19b` |
| 27 | `2026-09-18 19:35` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.7` | **TP1+BE** | **+1.01R** | `+2.85R` | `-0.24R` | `15b / 46b` |
| 28 | `2026-10-08 18:35` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **SL** | **-1.09R** | `+2.73R` | `-1.07R` | `- / 15b` |
| 29 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/4.0` | **SL** | **-1.02R** | `+0.37R` | `-1.01R` | `- / 15b` |
| 30 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `FVG50` | `2.6/4.0` | **TP1+BE** | **+1.25R** | `+2.61R` | `-0.28R` | `18b / 40b` |
| 31 | `2026-11-04 09:30` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `2.8/3.7` | **TP1+TP2** | **+3.23R** | `+3.66R` | `-0.70R` | `36b / 37b` |
| 32 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.65R** | `+3.28R` | `-0.87R` | `0b / 1b` |
| 33 | `2026-11-16 17:00` | SELL | **S** | `LDN` | `MANIP` | `IRL->ERL` | `FVG50` | `3.0/4.0` | **SL** | **-1.07R** | `+0.44R` | `-1.05R` | `- / 3b` |
| 34 | `2026-11-17 15:45` | SELL | **A** | `LDN/SB` | `SS` | `NO_NARR` | `tCISD` | `2.0/3.4` | **TP1+BE** | **+0.96R** | `+2.22R` | `-0.40R` | `18b / 36b` |
| 35 | `2026-12-07 11:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `2.7/3.2` | **SL** | **-1.03R** | `+1.27R` | `-1.02R` | `- / 49b` |
| 36 | `2026-12-08 15:00` | SELL | **S** | `LDN` | `MANIP` | `ERL->IRL` | `FVG50` | `3.0/4.0` | **TP1+TP2** | **+3.45R** | `+3.97R` | `-0.42R` | `64b / 66b` |
| 37 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+TP2** | **+2.92R** | `+3.81R` | `-0.61R` | `15b / 22b` |
| 38 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.1` | **SL** | **-1.04R** | `+0.26R` | `-1.03R` | `- / 6b` |
| 39 | `2026-12-18 15:55` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.4/3.5` | **TP1+TP2** | **+2.90R** | `+3.44R` | `-0.04R` | `2b / 15b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-03** | 5 | 40.0% (2/5) | 40.0% | +2.84R | +0.57R | 1.91 | 1.88R | 10.8 |
| **2026-04** | 4 | 0.0% (0/4) | 0.0% | -4.22R | -1.05R | 0.00 | 0.56R | 7.5 |
| **2026-05** | 3 | 0.0% (0/3) | 0.0% | -3.16R | -1.05R | 0.00 | 0.45R | 17.3 |
| **2026-06** | 4 | 50.0% (2/4) | 50.0% | +3.00R | +0.75R | 2.45 | 1.87R | 26.0 |
| **2026-07** | 6 | 66.7% (4/6) | 50.0% | +8.31R | +1.39R | 4.92 | 2.31R | 61.0 |
| **2026-08** | 3 | 66.7% (2/3) | 33.3% | +3.14R | +1.05R | 4.11 | 2.26R | 26.3 |
| **2026-09** | 2 | 100.0% (2/2) | 50.0% | +4.45R | +2.22R | 99.90 | 3.41R | 32.5 |
| **2026-10** | 3 | 33.3% (1/3) | 0.0% | -0.86R | -0.29R | 0.59 | 1.90R | 23.3 |
| **2026-11** | 4 | 75.0% (3/4) | 50.0% | +5.78R | +1.45R | 6.41 | 2.40R | 19.2 |
| **2026-12** | 5 | 60.0% (3/5) | 60.0% | +7.20R | +1.44R | 4.47 | 2.55R | 31.6 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Core (LDN + LDN/SB + NY-AM)** | 22 | 63.6% (14/22) | 45.5% | +25.14R | +1.14R | 3.99 | 2.18R | 28.8 |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 17 | 29.4% (5/17) | 23.5% | +1.33R | +0.08R | 1.11 | 1.64R | 24.8 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 16 | 25.0% (4/16) | 25.0% | +0.30R | +0.02R | 1.02 | 1.59R | 25.6 |
| **LDN** | 12 | 66.7% (8/12) | 33.3% | +12.35R | +1.03R | 3.92 | 2.07R | 21.3 |
| **NY** | 11 | 63.6% (7/11) | 54.5% | +13.82R | +1.26R | 4.30 | 2.34R | 35.4 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 16 | 25.0% (4/16) | 25.0% | +0.30R | +0.02R | 1.02 | 1.59R | 25.6 |
| **NY-AM** | 11 | 63.6% (7/11) | 54.5% | +13.82R | +1.26R | 4.30 | 2.34R | 35.4 |
| **LDN/SB** | 6 | 50.0% (3/6) | 16.7% | +1.78R | +0.30R | 1.56 | 1.43R | 11.2 |
| **LDN** | 5 | 80.0% (4/5) | 60.0% | +9.54R | +1.91R | 9.94 | 2.75R | 35.4 |
| **LDNC** | 1 | 100.0% (1/1) | 0.0% | +1.03R | +1.03R | 99.90 | 2.53R | 12.0 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 21 | 47.6% (10/21) | 38.1% | +15.32R | +0.73R | 2.32 | 1.97R | 28.2 |
| **MANIP** | 17 | 47.1% (8/17) | 35.3% | +10.19R | +0.60R | 2.08 | 1.90R | 25.1 |
| **SS** | 1 | 100.0% (1/1) | 0.0% | +0.96R | +0.96R | 99.90 | 2.22R | 36.0 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 32 | 56.2% (18/32) | 40.6% | +29.29R | +0.92R | 2.99 | 2.11R | 26.0 |
| **Rank S** | 7 | 14.3% (1/7) | 14.3% | -2.81R | -0.40R | 0.55 | 1.23R | 31.7 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 26 | 57.7% (15/26) | 42.3% | +24.58R | +0.95R | 3.14 | 2.08R | 28.1 |
| **FVG50** | 13 | 30.8% (4/13) | 23.1% | +1.89R | +0.15R | 1.20 | 1.69R | 24.9 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 24 | 50.0% (12/24) | 37.5% | +17.82R | +0.74R | 2.41 | 2.00R | 29.4 |
| **NO_NARR** | 6 | 66.7% (4/6) | 33.3% | +5.29R | +0.88R | 3.56 | 1.89R | 23.7 |
| **ERL->IRL** | 4 | 50.0% (2/4) | 50.0% | +4.38R | +1.09R | 3.04 | 2.57R | 30.2 |
| **IRL->IRL** | 3 | 33.3% (1/3) | 33.3% | +1.07R | +0.36R | 1.52 | 1.71R | 21.3 |
| **ERL->ERL** | 2 | 0.0% (0/2) | 0.0% | -2.08R | -1.04R | 0.00 | 0.63R | 11.0 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 23 | 52.2% (12/23) | 34.8% | +16.56R | +0.72R | 2.43 | 1.90R | 30.9 |
| **BUY** | 16 | 43.8% (7/16) | 37.5% | +9.92R | +0.62R | 2.05 | 2.02R | 21.6 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 39 | 48.7% (19/39) | 35.9% | +26.48R | +0.68R | 2.26 | 1.95R | 27.1 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 39 | 48.7% (19/39) | 35.9% | +26.48R | +0.68R | 2.26 | 1.95R | 27.1 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +26.48R | +0.68R | 2.26 | `0.00R` |
| **Cap TP2 <= 3.5R** | +25.50R | +0.65R | 2.22 | `-0.98R` |
| **Cap TP2 <= 4.0R** | +26.46R | +0.68R | 2.26 | `-0.02R` |
| **Cap TP2 <= 4.5R** | +26.46R | +0.68R | 2.26 | `-0.02R` |
| **Cap TP2 <= 5.0R** | +26.46R | +0.68R | 2.26 | `-0.02R` |

## 6. Data Integrity & Structural Alerts

- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `1` chunk lama (`04_2026-08-31_to_2026-10-24.xlsx`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT.
