# Manual Pengguna Pair-Spesifik — XAUUSD & NASDAQ

Dokumentasi operasional dan referensi opsi *input* lengkap yang **dipisahkan per instrumen (`XAUUSD` & `NASDAQ`) dan per skrip (`01_compass` & `02_trigger`)**, dilengkapi PDF siap cetak A4 hasil kompilasi otomatis `scripts/build_manuals.py`.

---

## Navigasi Cepat Manual

| Pair | Skrip | Panduan & Anotasi | Opsi & Kalibrasi (100% Input) | PDF Gabungan Siap Baca |
| :--- | :--- | :--- | :--- | :--- |
| **XAUUSD** (`FX:XAUUSD`) | **01 Compass** (`v3`) | [01_panduan_dan_anotasi.md](xauusd/01_compass/01_panduan_dan_anotasi.md) | [02_opsi_dan_kalibrasi.md](xauusd/01_compass/02_opsi_dan_kalibrasi.md) *(64 input)* | [XAUUSD_01_Compass_Manual.pdf](xauusd/01_compass/XAUUSD_01_Compass_Manual.pdf) |
| **XAUUSD** (`FX:XAUUSD`) | **02 Trigger** (`Single v6.5` & `MTF v1.0`) | [01_panduan_dan_anotasi.md](xauusd/02_trigger/01_panduan_dan_anotasi.md) | [02_opsi_dan_kalibrasi.md](xauusd/02_trigger/02_opsi_dan_kalibrasi.md) *(164 input unik)* | [XAUUSD_02_Trigger_Manual.pdf](xauusd/02_trigger/XAUUSD_02_Trigger_Manual.pdf) |
| **NASDAQ** (`OANDA:NAS100USD`) | **01 Compass** (`v3`) | [01_panduan_dan_anotasi.md](nasdaq/01_compass/01_panduan_dan_anotasi.md) | [02_opsi_dan_kalibrasi.md](nasdaq/01_compass/02_opsi_dan_kalibrasi.md) *(64 input)* | [NASDAQ_01_Compass_Manual.pdf](nasdaq/01_compass/NASDAQ_01_Compass_Manual.pdf) |
| **NASDAQ** (`OANDA:NAS100USD`) | **02 Trigger** (`Single v6.5` & `MTF v1.0`) | [01_panduan_dan_anotasi.md](nasdaq/02_trigger/01_panduan_dan_anotasi.md) | [02_opsi_dan_kalibrasi.md](nasdaq/02_trigger/02_opsi_dan_kalibrasi.md) *(164 input unik)* | [NASDAQ_02_Trigger_Manual.pdf](nasdaq/02_trigger/NASDAQ_02_Trigger_Manual.pdf) |

---

## Ringkasan Perbedaan Kalibrasi XAUUSD vs NASDAQ

| Parameter Kunci | XAUUSD (`pairs/xauusd/`) | NASDAQ (`pairs/nasdaq/`) |
| :--- | :--- | :--- |
| **Simbol Chart & SMT** | `FX:XAUUSD` + `FX:XAGUSD` (`Pair 2 Aset`, `inv_comp1=false`) | `OANDA:NAS100USD` + `OANDA:SPX500USD` + `OANDA:US30USD` (**`Triad GxT 3 Aset`**) |
| **Kill Zones Aktif (NY)** | `Asia` (`2000-0000`), `LDN` (`0200-0500`), `NY AM` (`0700-1000`, COMEX `08:20` + `08:30`), `LDNC` (`1000-1200`), `NY PM OFF`, `Macros OFF` | `Asia OFF`, `LDN` (`0200-0500`), `NY AM` (`0830-1100`, Cash Open `09:30` + `08:30`), `LDNC OFF`, **`NY PM ON`** (`1330-1600`), **`Macros ON`** |
| **Level Makro & ERL** | `08:20 O` + `08:30 O` ON; `09:30 O` / `NWOG` / `NDOG` / `NY PM H/L` / `Prev RTH` OFF | `08:30 O` + `09:30 O` + `NWOG/NDOG` + `NY PM H/L` + `Prev RTH` (`09:30-16:00`) **ON**; `08:20 O` OFF |
| **Gatekeeper (`01_compass`)** | `ADR 85% AVOID`, `S&D PDH+PDL AVOID`, `S&D Asia CAUTION (min 15% ADR)`, `Fri PM >= 11:00 NY` | `ADR 100% CAUTION`, `S&D PDH+PDL AVOID`, `S&D Asia CAUTION (min 20% ADR)`, `Fri PM >= 12:00 NY` |
| **ATR, Displace & Anti-Run** | `use_smooth_atr = false`, `disp_atr_mult = 0.65`, `run_atr_max = 1.2` | `use_smooth_atr = true` (anti-spike `09:30 NY`), `disp_atr_mult = 0.7`, `run_atr_max = 1.35` |
| **Stop Loss & Buffer Entry** | Pure ICT Swing SL (`Points 0.5`, `min_sl_atr = 0.0`, `Skip Setup`, `min_sl_pct = 0.10%`) + `conf_ent_buf = Points 1.0` (`10` pips / `$1.00`) | `ATR Fraction 0.12`, `min_sl_atr = 0.6` (`Perluas SL ke Min ATR`), `min_sl_pct = 0.0%`, `conf_ent_buf = Off (0.0)` |
| **Target & Proteksi** | `fvg_entry_lvl = "50% CE"`, `max_tp1_rr = 3.0`, `max_tp2_rr = 4.0`, `BE = TP1 Hit (Partial + BE)` | `fvg_entry_lvl = "50% CE"`, `max_tp1_rr = 3.0`, `max_tp2_rr = 4.0`, `BE = TP1 Hit (Partial + BE)` |

---

## Cara Pasang 2 Slot Indikator Live di TradingView

1. **Slot 1 — Peta Makro & Gatekeeper (`overlay=true`)**: pasang `pairs/<pair>/01_compass_<pair>.pine`. Panel `COMPASS v3` muncul di **Top Right** dan label garis ERL di lane kanan **`48+`**.
2. **Slot 2 — Mesin Eksekusi Live (`overlay=false` + `force_overlay=true`)**: pilih salah satu antara `pairs/<pair>/indicators/01_trigger_single_<pair>.pine` (`v6.5`) atau `pairs/<pair>/indicators/02_trigger_mtf_<pair>.pine` (`v1.0`). Panel checklist muncul di **Bottom Right**, label rencana aktif di lane **`6..40`**, dan pita **Quarterly Theory (`Weekly`/`Daily 6H`/`90m`/`Micro`)** otomatis terpasang sebagai *sub-pane* di bawah chart utama.
3. **Aturan Wajib saat Memasang / Update Skrip**:
   - **Remove & Re-Add**: jika sebelumnya chart memakai versi `overlay=true`, hapus indikator lama lalu **Add to chart** ulang agar *sub-pane* QT bawah muncul.
   - **Reset Settings**: setiap kali mengganti kode di Pine Editor, klik **Settings → Defaults → Reset settings** agar pemetaan enum TradingView tetap terkunci sesuai preset (`4H + 1H Aligned`, dll.).
4. **Untuk Backtest & Strategy Tester (`strategy()`)**: gunakan skrip di `pairs/<pair>/strategies/` (`01_backtest_single_<pair>.pine` `v3.3` atau `02_backtest_mtf_<pair>.pine` `v1.1`). Dokumentasi referensi lintas semua 5 skrip tersedia di [docs/05_script_options_and_annotations.md](../docs/05_script_options_and_annotations.md).

---

## Rebuild Otomatis Seluruh PDF Manual

```bash
python3 scripts/build_manuals.py
```
