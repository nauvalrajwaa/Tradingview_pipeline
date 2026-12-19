# Backtest Analysis Report — `FX:XAUUSD` (5 minutes)

- **Generated**: `2026-12-20 01:07`
- **Source Chunks**: 4 file(s) (`2026-05-11_to_2026-07-06_xauusd_m5.xlsx, 2026-07-06_to_2026-08-31_xauusd_m5.xlsx, 2026-08-31_to_2026-10-26_xauusd_m5.xlsx, 2026-10-26_to_2026-12-19_xauusd_m5.xlsx`; duplicates removed: `0`)
- **Trading Span**: `2026-05-29 09:00` → `2026-12-18 17:10` (~`204` calendar days)
- **Key Settings**: Gatekeeper=`Hard Block (Stop Signal)` | Bias=`4H + 1H Aligned` | SMT=`Pair (2 Aset)` (`OANDA:XAGUSD` / `TVC:DXY`) | Commission=`0` | Slippage=`0 ticks`

> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = 32`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.

## 1. Headline Metrics (Per-Setup, 1R Normalized)

| Metrik | Nilai | Catatan |
| :--- | :---: | :--- |
| **Total Setups (Filled)** | **32** | 10 TP2 / 6 TP1+BE / 16 SL |
| **Win Rate (TP1+ / Full TP2)** | **50.0% / 31.2%** | 16/32 mencapai TP1+, 10/32 penuh ke TP2 |
| **Net Return (R / USD)** | **+24.55R** (`$2,455.21`) | Basis 1R = `$100` |
| **Expectancy / Setup** | **+0.77R** | Payoff Ratio `2.54×` |
| **Profit Factor** | **2.54** | Gross Win / Gross Loss |
| **Max Drawdown (Closed R)** | **-6.00R** | Return/MaxDD `4.09×`, Max Loss Streak `6` |
| **Trade Frequency & Max Dry Spell** | **1.10 / minggu** | Jeda terpanjang tanpa trade: `20` hari |
| **Avg / Median Holding Time** | **29.0b (2.4j) / 15b** | Timeframe `5 minutes` |
| **Winner vs Loser Duration** | **44.2b vs 13.8b** | Winner rata-rata `3.7j`, Loser `1.1j` |

## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)

| Skenario Biaya | Asumsi Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Export (0×)** | `-0.00R` | +24.55R | +0.77R | 2.54 | -6.00R |
| **Realistic 1.0× (Gold CFD ~0.10R)** | `-0.10R` | +21.35R | +0.67R | 2.21 | -6.76R |
| **Stress 1.5× (~0.15R)** | `-0.15R` | +19.75R | +0.62R | 2.07 | -7.16R |
| **Heavy Stress 2.0× (~0.20R)** | `-0.20R` | +18.15R | +0.57R | 1.95 | -7.56R |

## 3. Trade-by-Trade Audit (Awal sampai Akhir)

| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `2026-05-29 09:00` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.5/4.3` | **SL** | **-1.00R** | `+1.18R` | `-1.00R` | `- / 48b` |
| 2 | `2026-06-09 20:50` | BUY | **A** | `NY-AM` | `NONE` | `IRL->IRL` | `tCISD` | `2.2/3.1` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 4b` |
| 3 | `2026-06-18 13:20` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.3` | **TP1+TP2** | **+2.87R** | `+3.33R` | `-0.83R` | `26b / 30b` |
| 4 | `2026-06-29 08:10` | BUY | **A** | `ASIA` | `NONE` | `IRL->IRL` | `FVG50` | `4.2/5.0` | **SL** | **-1.00R** | `+1.68R` | `-1.00R` | `- / 52b` |
| 5 | `2026-07-02 09:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `3.9/4.6` | **SL** | **-1.00R** | `+0.12R` | `-1.00R` | `- / 1b` |
| 6 | `2026-07-06 22:10` | BUY | **A** | `LDNC` | `NONE` | `IRL->ERL` | `tCISD` | `2.2/2.7` | **TP1+BE** | **+1.11R** | `+2.56R` | `-0.62R` | `3b / 12b` |
| 7 | `2026-07-10 08:00` | BUY | **A** | `ASIA` | `NONE` | `ERL->ERL` | `FVG50` | `2.4/4.6` | **SL** | **-1.00R** | `+0.90R` | `-1.00R` | `- / 7b` |
| 8 | `2026-07-10 20:40` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `3.0/3.7` | **TP1+TP2** | **+3.34R** | `+3.65R` | `-0.83R` | `147b / 182b` |
| 9 | `2026-07-24 21:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **TP1+TP2** | **+2.76R** | `+3.04R` | `-0.56R` | `78b / 78b` |
| 10 | `2026-07-31 08:15` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `3.2/3.8` | **TP1+TP2** | **+3.46R** | `+3.77R` | `-0.19R` | `81b / 85b` |
| 11 | `2026-08-03 09:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `5.4/6.0` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 0b` |
| 12 | `2026-08-20 15:50` | SELL | **A** | `LDN` | `NONE` | `ERL->IRL` | `tCISD` | `2.8/3.4` | **TP1+TP2** | **+3.10R** | `+3.41R` | `-0.49R` | `35b / 38b` |
| 13 | `2026-08-25 14:30` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.3/3.5` | **TP1+BE** | **+1.14R** | `+2.85R` | `-0.35R` | `7b / 10b` |
| 14 | `2026-09-09 11:05` | BUY | **A** | `ASIA` | `NONE` | `IRL->ERL` | `FVG50` | `4.5/5.3` | **TP1+TP2** | **+4.88R** | `+5.33R` | `-0.23R` | `20b / 23b` |
| 15 | `2026-09-14 19:10` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `FVG50` | `7.5/8.5` | **SL** | **-1.00R** | `+0.30R` | `-1.00R` | `- / 1b` |
| 16 | `2026-09-18 19:35` | SELL | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.7` | **TP1+BE** | **+1.04R** | `+2.86R` | `-0.23R` | `15b / 46b` |
| 17 | `2026-10-08 07:10` | SELL | **A** | `ASIA` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/2.6` | **SL** | **-1.00R** | `+0.00R` | `-1.00R` | `- / 0b` |
| 18 | `2026-10-08 18:35` | BUY | **A** | `NY-AM` | `NONE` | `ERL->IRL` | `FVG50` | `4.6/5.5` | **SL** | **-1.00R** | `+2.76R` | `-1.00R` | `- / 15b` |
| 19 | `2026-10-12 22:55` | BUY | **A** | `LDNC` | `NONE` | `IRL->ERL` | `FVG50` | `3.7/7.7` | **SL** | **-1.00R** | `+0.42R` | `-1.00R` | `- / 6b` |
| 20 | `2026-10-13 01:30` | BUY | **A** | `NY/SB` | `NONE` | `IRL->ERL` | `tCISD` | `2.5/3.1` | **SL** | **-1.00R** | `+0.18R` | `-1.00R` | `- / 1b` |
| 21 | `2026-10-14 08:40` | SELL | **A** | `ASIA` | `NONE` | `ERL->ERL` | `tCISD` | `2.5/5.2` | **SL** | **-0.99R** | `+0.38R` | `-0.99R` | `- / 15b` |
| 22 | `2026-10-20 23:00` | BUY | **A** | `LDNC/SB` | `NONE` | `IRL->ERL` | `tCISD` | `4.3/5.2` | **SL** | **-1.00R** | `+0.25R` | `-1.00R` | `- / 12b` |
| 23 | `2026-10-27 14:20` | SELL | **A** | `LDN` | `MANIP` | `NO_NARR` | `FVG50` | `2.6/5.5` | **TP1+BE** | **+1.31R** | `+2.63R` | `-0.26R` | `18b / 40b` |
| 24 | `2026-10-29 15:10` | SELL | **A** | `LDN/SB` | `NONE` | `IRL->ERL` | `FVG50` | `3.7/10.3` | **TP1+BE** | **+1.86R** | `+5.53R` | `-0.12R` | `7b / 11b` |
| 25 | `2026-11-04 09:30` | BUY | **A** | `ASIA` | `MANIP` | `IRL->ERL` | `FVG50` | `2.8/3.7` | **TP1+TP2** | **+3.25R** | `+3.67R` | `-0.70R` | `36b / 37b` |
| 26 | `2026-11-12 20:05` | SELL | **A** | `NY-AM` | `MANIP` | `IRL->ERL` | `tCISD` | `2.1/3.3` | **TP1+TP2** | **+2.69R** | `+3.30R` | `-0.85R` | `0b / 1b` |
| 27 | `2026-11-16 17:00` | SELL | **A** | `LDN` | `NONE` | `IRL->ERL` | `FVG50` | `4.5/5.4` | **SL** | **-1.00R** | `+0.46R` | `-1.00R` | `- / 3b` |
| 28 | `2026-12-07 11:00` | SELL | **S** | `ASIA` | `MANIP` | `IRL->ERL` | `tCISD` | `2.7/3.2` | **SL** | **-1.00R** | `+1.28R` | `-1.00R` | `- / 49b` |
| 29 | `2026-12-08 15:00` | SELL | **S** | `LDN` | `MANIP` | `ERL->IRL` | `FVG50` | `3.7/4.4` | **TP1+BE** | **+1.83R** | `+4.13R` | `-0.40R` | `65b / 78b` |
| 30 | `2026-12-09 20:15` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.1/3.8` | **TP1+TP2** | **+2.96R** | `+3.83R` | `-0.59R` | `15b / 22b` |
| 31 | `2026-12-10 19:30` | BUY | **A** | `NY-AM` | `NONE` | `IRL->ERL` | `tCISD` | `2.4/3.1` | **SL** | **-1.00R** | `+0.27R` | `-1.00R` | `- / 6b` |
| 32 | `2026-12-18 15:55` | SELL | **A** | `LDN/SB` | `MANIP` | `NO_NARR` | `tCISD` | `2.4/3.5` | **TP1+TP2** | **+2.93R** | `+3.46R` | `-0.02R` | `2b / 15b` |

## 4. Performance Breakdowns

### By Month (Chronological Equity Regime)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-10** | 8 | 25.0% (2/8) | 0.0% | -2.83R | -0.35R | 0.53 | 1.52R | 12.5 |
| **2026-07** | 6 | 66.7% (4/6) | 50.0% | +8.68R | +1.45R | 5.35 | 2.34R | 60.8 |
| **2026-12** | 5 | 60.0% (3/5) | 40.0% | +5.73R | +1.15R | 3.88 | 2.59R | 34.0 |
| **2026-06** | 3 | 33.3% (1/3) | 33.3% | +0.87R | +0.29R | 1.43 | 1.67R | 28.7 |
| **2026-08** | 3 | 66.7% (2/3) | 33.3% | +3.24R | +1.08R | 4.23 | 2.09R | 16.0 |
| **2026-09** | 3 | 66.7% (2/3) | 33.3% | +4.92R | +1.64R | 5.92 | 2.83R | 23.3 |
| **2026-11** | 3 | 66.7% (2/3) | 66.7% | +4.95R | +1.65R | 5.96 | 2.48R | 13.7 |
| **2026-05** | 1 | 0.0% (0/1) | 0.0% | -1.00R | -1.00R | 0.00 | 1.18R | 48.0 |

### By Core vs Non-Core Sessions

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Core (LDN + LDN/SB + NY-AM)** | 17 | 70.6% (12/17) | 41.2% | +22.84R | +1.34R | 5.58 | 2.69R | 34.1 |
| **Non-Core (ASIA + LDNC + NY-PM/SB)** | 15 | 26.7% (4/15) | 20.0% | +1.71R | +0.11R | 1.16 | 1.45R | 23.2 |

### By 3 Major Sessions (ASIA / LDN / NY)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 11 | 27.3% (3/11) | 27.3% | +3.60R | +0.33R | 1.45 | 1.66R | 28.8 |
| **LDN** | 11 | 72.7% (8/11) | 27.3% | +13.15R | +1.20R | 5.39 | 2.64R | 23.2 |
| **NY** | 10 | 50.0% (5/10) | 40.0% | +7.80R | +0.78R | 2.56 | 2.02R | 35.6 |

### By Sub-Session

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ASIA** | 11 | 27.3% (3/11) | 27.3% | +3.60R | +0.33R | 1.45 | 1.66R | 28.8 |
| **NY-AM** | 9 | 55.6% (5/9) | 44.4% | +8.80R | +0.98R | 3.21 | 2.22R | 39.4 |
| **LDN** | 5 | 80.0% (4/5) | 40.0% | +8.11R | +1.62R | 9.13 | 2.79R | 37.8 |
| **LDN/SB** | 3 | 100.0% (3/3) | 33.3% | +5.93R | +1.98R | 99.90 | 3.95R | 12.0 |
| **LDNC** | 2 | 50.0% (1/2) | 0.0% | +0.11R | +0.05R | 1.11 | 1.49R | 9.0 |
| **LDNC/SB** | 1 | 0.0% (0/1) | 0.0% | -1.00R | -1.00R | 0.00 | 0.25R | 12.0 |
| **NY/SB** | 1 | 0.0% (0/1) | 0.0% | -1.00R | -1.00R | 0.00 | 0.18R | 1.0 |

### By SMT Confluence

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NONE** | 26 | 42.3% (11/26) | 26.9% | +13.54R | +0.52R | 1.90 | 1.89R | 27.2 |
| **MANIP** | 6 | 83.3% (5/6) | 50.0% | +11.02R | +1.84R | 12.04 | 3.08R | 36.7 |

### By Rank

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rank A** | 30 | 50.0% (15/30) | 33.3% | +23.72R | +0.79R | 2.58 | 2.07R | 26.7 |
| **Rank S** | 2 | 50.0% (1/2) | 0.0% | +0.84R | +0.42R | 1.84 | 2.71R | 63.5 |

### By Entry PD Array Source

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **tCISD** | 18 | 61.1% (11/18) | 44.4% | +20.41R | +1.13R | 3.92 | 2.13R | 33.7 |
| **FVG50** | 14 | 35.7% (5/14) | 14.3% | +4.14R | +0.30R | 1.46 | 2.08R | 23.0 |

### By Narrative

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IRL->ERL** | 23 | 52.2% (12/23) | 34.8% | +20.37R | +0.89R | 2.85 | 2.09R | 28.9 |
| **ERL->IRL** | 3 | 66.7% (2/3) | 33.3% | +3.94R | +1.31R | 4.94 | 3.43R | 43.7 |
| **ERL->ERL** | 2 | 0.0% (0/2) | 0.0% | -1.99R | -1.00R | 0.00 | 0.64R | 11.0 |
| **IRL->IRL** | 2 | 0.0% (0/2) | 0.0% | -2.00R | -1.00R | 0.00 | 0.84R | 28.0 |
| **NO_NARR** | 2 | 100.0% (2/2) | 50.0% | +4.23R | +2.12R | 99.90 | 3.04R | 27.5 |

### By Direction (BUY vs SELL)

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SELL** | 18 | 61.1% (11/18) | 33.3% | +18.58R | +1.03R | 3.66 | 2.37R | 36.3 |
| **BUY** | 14 | 35.7% (5/14) | 28.6% | +5.97R | +0.43R | 1.66 | 1.78R | 19.6 |

### By Planned TP1 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R1 <= 3.0R** | 19 | 63.2% (12/19) | 42.1% | +21.51R | +1.13R | 4.08 | 2.19R | 31.2 |
| **Plan R1 > 3.0R** | 13 | 30.8% (4/13) | 15.4% | +3.04R | +0.23R | 1.34 | 1.99R | 25.8 |

### By Planned TP2 Target Distance

| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plan R2 <= 4.0R** | 17 | 70.6% (12/17) | 52.9% | +25.65R | +1.51R | 6.14 | 2.44R | 36.2 |
| **Plan R2 > 4.0R** | 15 | 26.7% (4/15) | 6.7% | -1.10R | -0.07R | 0.90 | 1.74R | 20.8 |

## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)

| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline (Tanpa Cap R2)** | +24.55R | +0.77R | 2.54 | `0.00R` |
| **Cap TP2 <= 3.5R** | +27.25R | +0.85R | 2.70 | `+2.69R` |
| **Cap TP2 <= 4.0R** | +28.04R | +0.88R | 2.75 | `+3.49R` |
| **Cap TP2 <= 4.5R** | +26.30R | +0.82R | 2.65 | `+1.75R` |
| **Cap TP2 <= 5.0R** | +26.80R | +0.84R | 2.68 | `+2.25R` |

## 6. Data Integrity & Structural Alerts

- **Cross-Broker SMT Feed Mismatch**: Chart memakai **`FX:XAUUSD`** sedangkan Comp1 memakai **`OANDA:XAGUSD`**. Samakan broker chart dengan pembanding (mis. `OANDA:XAUUSD` + `OANDA:XAGUSD`) agar timestamp/tick parity 100% akurat.
- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `3` chunk lama (`2026-05-11_to_2026-07-06_xauusd_m5.xlsx, 2026-07-06_to_2026-08-31_xauusd_m5.xlsx, 2026-08-31_to_2026-10-26_xauusd_m5.xlsx`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT.
- **Micro-SL Hazard (`SL < $3.00`)**: Ditemukan `4` setup dengan jarak SL sangat sempit (`< $3.00`, terkecil `$0.27`) dengan Win Rate `0/4` (`0%`). Perlu floor `min_sl_atr` agar limit `FVG50` tidak memasang SL seukuran spread.
