# Bagian 2 — Referensi 100% Opsi Input & Kalibrasi (`NASDAQ 02 Trigger`)

## 1. Ringkasan Kalibrasi Bawaan NASDAQ (`indicators/`)

| Kategori | Default Terkunci NASDAQ (`Single v6.5` & `MTF v1.0`) | Efek Langsung di Chart Indeks |
| :--- | :--- | :--- |
| **GxT Triad SMT (3 Aset)** | `smt_mode = "Triad (GxT: 3 Aset)"`, `sym_comp1 = "OANDA:SPX500USD"`, `sym_comp2 = "OANDA:US30USD"`, `inv_comp1/2 = false` | Membandingkan `NAS100` vs `SPX500` vs `US30` seketika; mengaktifkan penuh `SS ✓`, `SMT BRK` (2-vs-1), `MANIP`, `SMT`, dan `PROX`. |
| **Smooth ATR & Anti-Run** | `use_smooth_atr = true`, `disp_atr_mult = 0.7`, `run_atr_max = 1.35` | `max(ATR14, 0.8×ATR50)` meredam distorsi spike `09:30 NY` sehingga filter displacement dan anti-run tetap proporsional. |
| **Stop Loss ATR Fraction** | `sl_buf_mode = "ATR Fraction"`, `sl_buf_val = 0.12`, `min_sl_atr = 0.6`, `min_sl_action = "Perluas SL ke Min ATR"`, `min_sl_pct = 0.0` | Jika SL struktural terlalu sempit (`< 0.6×Smooth ATR`), SL diperluas otomatis ke `0.6×ATR` (bukan di-skip) untuk meredam *wick* indeks. |
| **Entry & Buffer `tCISD/iFVG`** | `entry_prio = "FVG Dulu (ICT 2022)"`, `fvg_entry_lvl = "50% CE"`, `conf_ent_buf_mode = "Off"`, `conf_ent_buf_val = 0.0` | Limit `50% CE` FVG murni tanpa geseran buffer tambahan pada `tCISD`/`iFVG` sampai kalibrasi lanjutan selesai. |
| **Sesi & ERL Indeks** | `LDN (0200-0500)`, `NY AM (0830-1100)`, **`NY PM (1330-1600)`**, **`Macros ON`**, **`use_prev_rth_erl = true`** | Melacak sapuan `RTH H/L` (`09:30-16:00 NY`), `NY PM H/L`, dan menandai sinyal `KZ✓` selama `NY PM` serta `ICT Macros`. |
| **Target & Bias** | `bias_align_mode = "4H + 1H Aligned"`, `irl_tf_in = "H1"`, `max_tp1_rr = 3.0`, `max_tp2_rr = 4.0`, `BE = TP1 Hit` | Konsisten dengan plafon R:R teruji dan proteksi Break-Even setelah TP1. |

### Referensi Skrip Backtest Terkait (`strategies/`)
- `pairs/nasdaq/strategies/01_backtest_single_nasdaq.pine` (`v3.3`, `NQ.BT`, `strategy()` Single-TF 10K bar + Dashboard 18 baris + friction `0.002%` / `10` ticks).
- `pairs/nasdaq/strategies/02_backtest_mtf_nasdaq.pine` (`v1.1`, `NQ.MTF`, `strategy()` MTF 10K bar + Dashboard 22 baris + `LTF 1m Sync %`).

---

## 2. Tabel Lengkap Seluruh 164 Input Unik (`Single v6.5` ∪ `MTF v1.0` — NASDAQ)

> Mencakup **100% seluruh 150 input `core/trigger_position.pine` ∪ 150 input `core/mtf_trigger.pine` (`164` variabel unik)**, disusun sesuai urutan Settings TradingView beserta nilai default **aktual di `pairs/nasdaq/indicators/*.pine`**.

### Group 0 — `0. Kill Zones & Session ERL` (14 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Aktifkan Asia Kill Zone | `en_asia_kz` | Keduanya | `false` | `bool` | Mengaktifkan jendela waktu Asia KZ (`Comp` hanya shading/status; `IS`/`IM` tandai `KZ✓`; `SS`/`SM` izinkan entri bila Gatekeeper aktif). |
| Jam Asia KZ (NY) | `sess_asia` | Keduanya | `"2000-0000"` | `session` | Rentang jam New York untuk Asia Kill Zone dan pelacakan `Asia H/L`. |
| Aktifkan London Kill Zone | `en_ldn_kz` | Keduanya | `true` | `bool` | Mengaktifkan jendela London KZ. |
| Jam London KZ (NY) | `sess_ldn` | Keduanya | `"0200-0500"` | `session` | Rentang jam New York untuk London KZ dan pelacakan `LDN H/L`. |
| Aktifkan NY AM Kill Zone | `en_ny_kz` | Keduanya | `true` | `bool` | Mengaktifkan jendela NY AM KZ. |
| Jam NY AM KZ (NY) | `sess_ny` | Keduanya | `"0830-1100"` | `session` | Rentang jam New York untuk NY AM KZ dan pelacakan `NY H/L`. |
| Aktifkan London Close KZ | `en_ldnc_kz` | Keduanya | `false` | `bool` | Mengaktifkan jendela London Close KZ. |
| Jam London Close KZ (NY) | `sess_ldnc` | Keduanya | `"1000-1200"` | `session` | Rentang jam New York untuk London Close KZ (`LDNC`). |
| Aktifkan NY PM Kill Zone | `en_nypm_kz` | Keduanya | `true` | `bool` | Mengaktifkan jendela NY PM KZ serta pelacakan `NY PM H/L` sebagai ERL aktif. |
| Jam NY PM KZ (NY) | `sess_nypm` | Keduanya | `"1330-1600"` | `session` | Rentang jam New York untuk NY PM KZ. |
| Aktifkan Silver Bullet (03-04, 10-11, 14-15 NY) | `en_sb` | Keduanya | `true` | `bool` | Mengaktifkan deteksi jendela *Silver Bullet* (`03:00–04:00`, `10:00–11:00`, `14:00–15:00 NY`). |
| Cakupan Silver Bullet | `sb_scope` | Keduanya | `"Ikuti KZ Aktif"` | `["Ikuti KZ Aktif", "Semua 3 SB (03, 10, 14 NY)"]` | `Ikuti KZ Aktif`: SB hanya aktif jika sesi induknya (`LDN`/`NY`/`LDNC`/`NYPM`) aktif; `Semua 3 SB`: aktifkan ketiganya independen. |
| Aktifkan ICT Macros (09:50, 10:50, 13:50, 15:15 NY) | `en_macros` | Keduanya | `true` | `bool` | Mengaktifkan 4 jendela algoritma makro NY (`09:50–10:10`, `10:50–11:10`, `13:50–14:10`, `15:15–15:45 NY`). |
| Lacak Prev RTH H/L (09:30-16:00 NY) sebagai ERL | `use_prev_rth_erl` | Keduanya | `true` | `bool` | Menambahkan `RTH H/L` (`09:30–16:00 NY`) ke mesin deteksi *sweep* ERL dan target DOL. |

### Group 1 — `1. Aturan Baku, Bias Alignment & Filter Rank` (6 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Minimal Rank Setup Ditampilkan | `min_rank_in` | Keduanya | `"A (Min 4/5)"` | `["S (Full 5/5)", "A (Min 4/5)", "B (Min 3/5)", "C (Semua Trigger + MSS)"]` | Ambang skor minimum dari 5 pilar agar proposal setup ditampilkan atau dieksekusi. |
| Maksimal Timeframe LTF (Wajib MSS) | `max_ltf_in` | `Single` | `"M30"` | `["M30", "M15", "M5"]` | Pada `IS`/`SS`: TF chart di atas batas ini menghentikan kalkulasi sinyal dan menampilkan peringatan di panel. Pada `SM`: legacy input (engine MTF otomatis membatasi chart `<= M15`). |
| Filter Arah Setup | `dir_mode` | Keduanya | `"Auto (Ikuti HTF Bias)"` | `["Auto (Ikuti HTF Bias)", "Manual: BUY Only", "Manual: SELL Only", "Both (Semua Arah)"]` | Mengunci arah setup yang diizinkan mengikuti bias HTF, manual satu arah, atau bebas dua arah. |
| Mode Alignment Bias HTF | `bias_align_mode` | Keduanya | `"4H + 1H Aligned"` | `["1H Only", "4H Only", "4H + 1H Aligned", "D + 4H Aligned", "D + 4H + 1H Aligned", "Custom TF"]` | Menentukan kombinasi *timeframe* struktur HTF yang harus searah sebelum bias aktif (`4H + 1H Aligned` adalah preset terkunci XAUUSD & NASDAQ). |
| Timeframe Custom Bias (Mode Custom TF) | `htf_bias_tf` | Keduanya | `"60"` | `timeframe` | Timeframe HTF yang dipakai ketika `bias_align_mode = "Custom TF"`. |
| Sembunyikan Garis SMT Berlawanan Arah | `hide_counter_smt` | Keduanya | `true` | `bool` | Menyembunyikan garis & label SMT di chart yang arahnya berlawanan dengan `allow_bull` / `allow_bear`. |

### Group 2 — `2. HTF IRL (Gap / FVG Minimal H1) & IRL Tap` (6 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Timeframe HTF IRL (M15 / H1 / 4H / D) | `irl_tf_in` | Keduanya | `"H1"` | `["M15", "H1", "4H", "Daily"]` | Timeframe FVG eksternal/internal yang dilacak non-repainting sebagai zona HTF IRL & target `DOL`. |
| Tampilkan Zona HTF IRL Terdekat (1 Bull + 1 Bear) | `show_htf_irl` | Keduanya | `true` | `bool` | Menggambar kotak `IRL <TF> (+)` dan `IRL <TF> (-)` terdekat yang belum ter-mitigasi (tetap tampil di `M30`/`H1` selama chart TF `<= irl_tf_in`). |
| Tampilkan Zona HTF iFVG Terdekat (Inversi IRL) | `show_htf_ifvg` | Keduanya | `true` | `bool` | Menggambar kotak *dashed* `iFVG <TF> (+)/(-)` terbaru hasil inversi FVG HTF beserta tag bias `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` (tetap tampil di `M30`/`H1` selama chart TF `<= irl_tf_in`). |
| Aktifkan Trigger IRL Tap + Displace -> MSS (Tanpa Sweep) | `enable_irl_tap` | Keduanya | `true` | `bool` | Mengizinkan sentuhan zona HTF IRL + *displacement* memicu `PendingSetup` menuju MSS tanpa perlu *sweep* level likuiditas. |
| IRL Tap (Tanpa Sweep) Maksimal Rank A (Rank S Wajib Sweep) | `cap_irl_tap_a` | Keduanya | `true` | `bool` | Membatasi skor setup berbasis `IRL Tap` maksimal `4/5` (Rank A) agar Rank S selalu eksklusif untuk setup berbasis *Sweep*. |
| Jarak Label HTF IRL ke Kanan (Bar) | `ext_irl` | Keduanya | `16` | `int` `2..40` | Perpanjangan kotak & posisi label zona HTF IRL ke kanan candle terakhir. |

### Group 3 — `3. Garis Likuiditas Aktif, Turtle Soup & Anti-Run` (17 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Panjang Pivot Internal Liquidity (Bar) | `sw_len` | Keduanya | `5` | `int` `2..20` | Jumlah bar kiri & kanan (`ta.pivothigh/low`) untuk mendeteksi titik `Int BSL` dan `Int SSL`. |
| Jumlah Garis Internal Liquidity Aktif per Sisi | `max_int_liq` | Keduanya | `2` | `int` `1..4` | Kapasitas antrean ring-buffer level internal liquidity yang dilacak per sisi (`Bull`/`Bear`). |
| Tandai Garis Internal Liquidity (Int SSL / Int BSL) | `show_int_liq` | Keduanya | `true` | `bool` | Menggambar garis & label `Int SSL` / `Int BSL` aktif di kanan chart. |
| Gaya Garis Internal Liquidity | `sty_int_liq` | `Single` | `"Dotted"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `Int SSL` / `Int BSL`. |
| Jarak Label Internal Liquidity (Bar) | `ext_int_liq` | `Single` | `6` | `int` `2..40` | Offset horizontal dasar label `Int SSL` / `Int BSL` di kanan chart. |
| Tandai Garis Major Swing ERL (ERL Sw H / L) | `show_erl_sw` | Keduanya | `true` | `bool` | Menggambar garis & label `ERL Sw H` / `ERL Sw L` aktif di kanan chart. |
| Gaya Garis Major Swing ERL | `sty_erl_sw` | `Single` | `"Dashed"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `ERL Sw H` / `ERL Sw L`. |
| Jarak Label Major Swing ERL (Bar) | `ext_erl_sw` | `Single` | `12` | `int` `2..40` | Offset horizontal dasar label `ERL Sw H` / `ERL Sw L`. |
| Tandai Garis & Label Sweep Valid / IRL Tap | `show_swp_line` | `Single` | `true` | `bool` | Menampilkan garis & label historis `TS`, `TS-2B`, `Swp+Disp`, `IRL Tap` saat tervalidasi. |
| Gaya Garis Sweep Valid | `sty_swp` | `Single` | `"Dashed"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis horizontal penanda level *sweep*/*IRL Tap*. |
| Anotasi Sweep Lawan Bias HTF (Visual Saja) | `counter_swp_mode` | Keduanya | `"ERL / Sesi Saja"` | `["Off (Bias Saja)", "ERL / Sesi Saja", "Semua (ERL + Internal)"]` | Menggambar sapuan berlawanan bias HTF bertag `[CB]` berwarna `col_warn` murni untuk konteks visual tanpa menghasilkan sinyal. |
| Turtle Soup Wajib Langsung Displace | `req_disp_on_ts` | Keduanya | `false` | `bool` | Jika `true`, `TS` / `TS-2B` tetap mewajibkan *displacement/FVG/tCISD* pada bar *reclaim* agar valid. |
| Maks Bar Reclaim + Displace (Filter Anti-Run) | `max_reclaim_bars` | Keduanya | `3` | `int` `1..8` | Batas bar maksimum sejak level tertembus untuk *reclaim* dan *displace* sebelum kandidat dibatalkan. |
| Smooth ATR Anti-09:30 NY (max(ATR14, 0.8*ATR50)) | `use_smooth_atr` | Keduanya | `true` | `bool` | Meredam distorsi `ATR(14)` akibat lonjakan candle open `09:30 NY` dengan batas bawah `0.8 × ATR(50)`. |
| Kekuatan Body Displacement (x ATR) | `disp_atr_mult` | Keduanya | `0.7` | `float` `0.2..2.5 (step 0.05)` | Ukuran body candle minimum (`abs(close - open) >= disp_atr_mult × ATR`) agar dianggap *displacement*. |
| Batas Close Tembus Dianggap RUN (x ATR) | `run_atr_max` | Keduanya | `1.35` | `float` `0.3..4.0 (step 0.1)` | Batas jarak penembusan *close* di luar level sebelum sapuan diklasifikasikan sebagai *breakout/RUN* dan kandidat dibatalkan. |
| Tandai Garis & Label Sweep Valid / IRL Tap | `show_swp_lbl` | `MTF` | `true` | `bool` | Padanan `show_swp_line` pada `IM`, `SS`, dan `SM` untuk menampilkan garis & label sweep/IRL Tap. |

### Group 4 — `4. MSS (LTF), FVG / tCISD / iFVG, Entry, SL & Lifecycle` (23 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Pivot MSS Kiri (Bar) | `mss_left` | Keduanya | `3` | `int` `1..15` | Jumlah bar kiri untuk deteksi *swing pivot* LTF yang menjadi level tembus MSS. |
| Pivot MSS Kanan (Bar) | `mss_right` | Keduanya | `2` | `int` `1..10` | Jumlah bar kanan konfirmasi pivot MSS (non-repainting setelah pivot terbentuk). |
| Maks Bar Menunggu MSS Setelah Sweep / IRL Tap | `max_wait_mss` | Keduanya | `18` | `int` `3..60` | Batas umur `PendingSetup` menunggu break MSS sebelum kedaluwarsa. |
| Wajib Displacement/FVG saat Break MSS | `req_mss_disp` | Keduanya | `false` | `bool` | Jika `true`, candle pemecah MSS wajib memiliki *displacement body* atau mencetak FVG baru. |
| Maks Usia FVG LTF untuk iFVG (Bar) | `fvg_lookback` | Keduanya | `12` | `int` `3..40` | Umur maksimum FVG LTF lawan arah agar masih sah diinversi menjadi `iFVG`. |
| Ukuran Min FVG Valid (x ATR) | `min_fvg_atr` | Keduanya | `0.15` | `float` `0.0..1.0 (step 0.05)` | Lebar minimum gap FVG (`× ATR`) agar dihitung untuk konfluensi entry & `iFVG`. |
| Tampilkan Garis & Label tCISD / iFVG di Chart | `show_conf_vis` | `Single` | `true` | `bool` | Menggambar garis & label `tCISD` dan `iFVG` saat terkonfirmasi. |
| Tampilkan Garis & Label MSS di Chart | `show_mss_vis` | `Single` | `true` | `bool` | Menggambar garis & label `MSS` di chart saat level struktur tertembus. |
| Model Titik ENTRY | `entry_type` | Keduanya | `"Limit (Retest PD Array)"` | `["Limit (Retest PD Array)", "Market (Close MSS)"]` | `Limit`: pasang limit order pada PD Array (`WAIT RETEST`); `Market`: langsung masuk di `close` bar MSS (`ACTIVE (MKT)`). |
| Prioritas Limit Entry | `entry_prio` | Keduanya | `"FVG Dulu (ICT 2022)"` | `["FVG Dulu (ICT 2022)", "tCISD / iFVG Dulu", "tCISD / iFVG Saja (Tanpa FVG)"]` | Urutan pemilihan harga *limit entry*: utamakan FVG (`FVG50`/`OTE`/`Outer Edge`), utamakan `tCISD`/`iFVG`, atau khusus `tCISD`/`iFVG` tanpa fallback FVG/EQ. |
| Level Retest FVG / OTE | `fvg_entry_lvl` | Keduanya | `"50% CE"` | `["Outer Edge", "50% CE", "OTE (0.65)"]` | Titik harga entry di dalam FVG (tepi luar, 50% tengah gap, atau retracement OTE 0.65). |
| Mode Buffer SL | `sl_buf_mode` | Keduanya | `"ATR Fraction"` | `["ATR Fraction", "Points", "Ticks"]` | Satuan jarak tambahan di luar *swing extreme* SL (`Points` 0.5 terkunci untuk XAUUSD; `ATR Fraction` untuk NASDAQ). |
| Nilai Buffer SL | `sl_buf_val` | Keduanya | `0.12` | `float` `0.0..500.0 (step 0.05)` | Besaran buffer SL sesuai satuan `sl_buf_mode`. |
| Min Jarak SL (x ATR, 0 = Nonaktif) | `min_sl_atr` | Keduanya | `0.6` | `float` `0.0..5.0 (step 0.1)` | Batas minimum jarak SL terhadap `ATR` (`0.0` untuk Pure ICT Swing SL di XAUUSD; `0.6` di NASDAQ). |
| Aksi jika SL < Min ATR | `min_sl_action` | Keduanya | `"Perluas SL ke Min ATR"` | `["Perluas SL ke Min ATR", "Skip Setup"]` | Tindakan saat jarak SL awal lebih kecil dari lantai minimum (`min_sl_atr` atau `min_sl_pct`): perlebar SL ke batas minimum atau batalkan setup (`Skip Setup`). |
| Max Jarak SL (x ATR, 0 = Nonaktif) | `max_sl_atr` | Keduanya | `3.5` | `float` `0.0..15.0 (step 0.25)` | Batas maksimum lebar SL terhadap `ATR` (`eff_max = max(max_sl_atr * ATR, min_sl_d)`); setup yang lebih lebar ditolak. |
| Mode Trigger True BE | `be_trigger_mode` | Keduanya | `"TP1 Hit (Partial + BE)"` | `["TP1 Hit (Partial + BE)", "1:1 R (Early BE)", "Off (Hold Full ke TP2)"]` | Menentukan kapan SL digeser ke Break-Even (`be_offset_atr`): saat hit TP1, saat mencapai 1:1R, atau tidak pernah BE. |
| Offset True BE saat Hit TP1 (x ATR) | `be_offset_atr` | Keduanya | `0.02` | `float` `0.0..0.5 (step 0.01)` | Jarak pengamanan profit kecil di atas/bawah harga entry (`× ATR`) saat SL pindah ke BE untuk menutup komisi. |
| Mode Early Entry (Sebelum MSS / V-Shape) | `early_mode` | Keduanya | `"iFVG + tCISD (Ketat)"` | `["Off (Wajib MSS)", "iFVG + tCISD (Ketat)", "iFVG Saja", "tCISD Saja"]` | Mengizinkan eksekusi sinyal V-shape *sebelum* swing MSS ditembus jika konfluensi PD Array sudah terpenuhi bersama *displacement*/*FVG*. |
| Early Entry Wajib di Dalam Kill Zone | `early_req_kz` | Keduanya | `true` | `bool` | Mewajibkan `in_kz_now = true` (Kill Zone / SB / Macro) agar `⚡EARLY` diizinkan terbit. |
| Early Entry Wajib Setelah IRL Tap / Sweep ERL | `early_req_poi` | Keduanya | `true` | `bool` | Mewajibkan adanya *POI* eksternal (`ERL` atau `HTF IRL`) sebelum sinyal `⚡EARLY` dapat terbit (mencegah early entry pada sapuan internal acak). |
| Tampilkan Garis & Label tCISD / iFVG di Chart | `show_conf_lbl` | `MTF` | `true` | `bool` | Padanan `show_conf_vis` pada `IM`, `SS`, dan `SM`. |
| Tampilkan Garis & Label MSS di Chart | `show_mss_lbl` | `MTF` | `true` | `bool` | Padanan `show_mss_vis` pada `IM`, `SS`, dan `SM`. |

### Group 5 — `5. Proteksi Plan Aktif, Pembersihan & Lifecycle` (10 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Lindungi Trade Aktif (FILLED / TP1 BE) dari Overwrite | `protect_active` | Keduanya | `true` | `bool` | Mencegah sinyal baru menimpa/menggantikan setup yang sudah berstatus `FILLED ✓`, `ACTIVE (MKT)`, `BE`, atau `TP1 HIT`. |
| Batal Limit saat Bias Berubah | `bias_inval_mode` | Keduanya | `"Mixed / Flip (Ketat)"` | `["Mixed / Flip (Ketat)", "Hard Flip Penuh", "HTF Induk Saja (4H Flip)", "Off (Tahan Setelah MSS)"]` | Aturan pembatalan limit `WAIT RETEST` (`INVALID (BIAS)`) jika bias HTF melemah/berbalik arah sebelum order terisi. |
| Batalkan Limit Order (WAIT RETEST) saat Lunch / Rollover | `sess_exp_limit` | Keduanya | `true` | `bool` | Saklar utama pembatalan limit order `WAIT RETEST` saat memasuki jendela waktu terlarang (`EXPIRED (SESS)`). |
| Cakupan Batal Sesi Limit | `sess_exp_scope` | Keduanya | `"Lunch + Rollover"` | `["Lunch + Rollover", "Rollover Saja (Lewati Lunch)", "Off (Hold Antar-Sesi)"]` | Memilih sesi mana yang membatalkan limit `WAIT RETEST` (`12:00–13:30 NY` Lunch dan/atau `16:00–18:00 NY` Rollover). |
| Auto Hapus Setup Invalid (SL / Missed / Expired / Bias Flip) | `auto_rm_inval` | Keduanya | `false` | `bool` | Jika `true` dan `keep_hist=false`, hapus gambar setup yang batal/SL agar chart bersih. |
| Auto Hapus Setup Setelah Hit TP2 / BE (Selesai) | `auto_rm_tp2` | Keduanya | `false` | `bool` | Jika `true` dan `keep_hist=false`, hapus gambar setup setelah selesai mengenai TP2/BE. |
| Batas Kadaluarsa Limit Order (Bar, 0 = Tanpa Batas) | `max_fill_bars` | Keduanya | `30` | `int` `0..500` | Jumlah bar maksimum limit `WAIT RETEST` menunggu tersentuh sebelum status menjadi `EXPIRED`. |
| Mode Backtest (Bekukan Riwayat Setup + Semua Annotasi) *(IS)* / Pertahankan Riwayat Setup Selesai di Chart *(IM)* | `keep_hist` | Keduanya | `true` | `bool` | Membekukan gambar setup yang sudah selesai/UPG ke riwayat chart (terkelola oleh ring-buffer) alih-alih menghapusnya. |
| Mode Ringkas saat Backtest (Anti-Timeout, Hemat Objek) | `bt_compact_hist` | `Single` | `false` | `bool` | Jika `true`, pada bar historis hanya menyimpan label sinyal utama (tanpa garis ENTRY/SL/TP historis) untuk menghemat kuota objek TradingView. |
| Maks Riwayat Plan di Chart (Ring-Buffer) | `max_trade_vis` | `MTF` | `25` | `int` `5..30` | Batas FIFO jumlah setup historis (`TradeVis`) di chart MTF sebelum yang terlama dihapus otomatis. |

### Group 6 — `6. GxT Triad SMT (SSMT + SMT Break + Strength Switch)` (17 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Mode Mesin SMT | `smt_mode` | Keduanya | `"Triad (GxT: 3 Aset)"` | `["Triad (GxT: 3 Aset)", "Pair (2 Aset)", "Off"]` | Memilih mode komparasi SMT; NASDAQ memakai `Triad (GxT: 3 Aset)` penuh (`NAS100 + SPX500 + US30`). |
| Aset Pembanding 1 (Comp1) | `sym_comp1` | Keduanya | `"OANDA:SPX500USD"` | `symbol` | Simbol pembanding utama (`Comp1`, samakan broker dengan chart utama untuk sinkronisasi candle). |
| Balik Korelasi Comp1 (Invert) | `inv_comp1` | Keduanya | `false` | `bool` | Membalik polaritas OHLC `Comp1` (aktifkan hanya jika berkorelasi terbalik dengan aset chart). |
| Aset Pembanding 2 (Comp2 - Triad) | `sym_comp2` | Keduanya | `"OANDA:US30USD"` | `symbol` | Simbol pembanding kedua khusus mode `Triad`. |
| Balik Korelasi Comp2 (Invert, mis. DXY) | `inv_comp2` | Keduanya | `false` | `bool` | Membalik polaritas OHLC `Comp2` (`true` untuk `TVC:DXY` vs Gold, `false` untuk `US30` vs `NAS100`). |
| Hidden SMT (Gunakan Body Candle) | `use_body_smt` | Keduanya | `false` | `bool` | Menggunakan harga *body* (`max/min(open, close)`) sebagai ganti *wick* (`high/low`) untuk mendeteksi divergensi SMT tersembunyi. |
| Ambang Close Proximity (% Range Siklus Lalu) | `smt_prox_pct` | Keduanya | `20.0` | `float` `1.0..50.0 (step 1.0)` | Batas jarak `%` aset tengah Triad terhadap ekstrem siklus lalu agar diklasifikasikan sebagai `CLOSE PROX` (`PROX`). |
| Strict Close Proximity (Tunggu SS / SMT Break / Manip) | `strict_close_prox` | Keduanya | `true` | `bool` | Jika `true`, kondisi `PROX` belum dianggap terkonfirmasi untuk skor Rank/eksekusi sampai naik menjadi `MANIP`, `SMT BRK`, atau `SS ✓`. |
| Aktifkan SMT Break Reversal (Triad 2-vs-1) | `en_smt_break` | Keduanya | `true` | `bool` | Mengizinkan status `SMT BRK` saat 2 dari 3 aset menyapu ekstrem siklus lalu sementara 1 aset bertahan. |
| Aktifkan Strength Switch (SS PSP 2-Bar) | `en_strength_sw` | Keduanya | `true` | `bool` | Mengaktifkan deteksi *Strength Switch* (PSP 2-bar antar aset *leader* vs *laggard*) sebagai konfirmasi SMT level tertinggi (`SS ✓`). |
| Jendela Confluence SMT (Bar) | `smt_window` | Keduanya | `12` | `int` `3..50` | Umur bar maksimum setelah SMT terakhir terkonfirmasi agar masih dihitung valid sebagai konfluensi saat MSS terjadi. |
| Tampilkan Garis SMT di Chart *(IS)* / Tampilkan Garis SMT di Chart (Ring-Buffer) *(IM)* | `show_smt_ln` | Keduanya | `true` | `bool` | Menggambar garis & label divergensi SMT di chart. |
| Hapus Garis SMT jika Invalid Total | `rm_inval_smt` | Keduanya | `false` | `bool` | Jika `false`, garis SMT yang batal berubah menjadi *dotted* bertag `x SMT`; jika `true`, garis langsung dihapus saat batal. |
| Aktifkan SMT 4H | `en_smt_4h` | Keduanya | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 4 Jam (`4H`). |
| Aktifkan SMT 1H | `en_smt_1h` | Keduanya | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 1 Jam (`1H`). |
| Aktifkan SMT Session (90m) | `en_smt_90m` | Keduanya | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 90 menit (`90m`; nonaktif otomatis saat `smt_feed_tf = "60m"`). |
| Maks Garis SMT di Chart | `max_smt_vis` | `MTF` | `25` | `int` `0..35` | Kapasitas FIFO ring-buffer garis & label SMT di chart. |

### Group 7 — `7. Target TP (Hybrid DOL + StdDev) & Filter R:R` (13 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Mode Target TP | `tp_mode` | Keduanya | `"Hybrid (DOL + StdDev)"` | `["Hybrid (DOL + StdDev)", "StdDev Saja (-2 & -2.5 SD)", "CRT Opposite Range"]` | `Hybrid`: memadukan target DOL terdekat & proyeksi StdDev leg MSS; `StdDev Saja`: pakai `-sd_tp1` & `-sd_tp2` SD; `CRT`: 50% & sisi lawan candle CRT. |
| Level StdDev 1 (SD) | `sd_tp1` | Keduanya | `2.0` | `float` `0.5..5.0 (step 0.25)` | Pengali proyeksi *Standard Deviation* untuk `TP1` dari rentang leg MSS (`abs(ref_lvl - sl_raw)`). |
| Level StdDev 2 (SD) | `sd_tp2` | Keduanya | `2.5` | `float` `1.0..6.0 (step 0.25)` | Pengali proyeksi *Standard Deviation* untuk `TP2` (`eff_sd2 = max(sd_tp2, sd_tp1 + 0.25)`). |
| Maksimal R:R DOL untuk TP2 (Di atas ini pakai SD) | `max_dol_rr` | Keduanya | `6.0` | `float` `2.5..15.0 (step 0.5)` | Jika jarak DOL di atas batas ini, `TP2` otomatis memakai proyeksi `SD` agar target tetap realistis. |
| Maksimal R:R TP1 Universal (0 = Tanpa Batas) | `max_tp1_rr` | Keduanya | `3.0` | `float` `0.0..15.0 (step 0.25)` | Plafon R:R maksimum untuk `TP1` (mencegah target `-2 SD` terlalu jauh melampaui `3R`). |
| Maksimal R:R TP2 Universal (Min TP1+0.5R, 0 = Bebas) | `max_tp2_rr` | Keduanya | `4.0` | `float` `0.0..20.0 (step 0.25)` | Plafon R:R maksimum untuk `TP2` (otomatis minimal `TP1 + 0.5R`). |
| Guard Rintangan DOL (< Min R:R) | `dol_obs_mode` | Keduanya | `"Warn Only"` | `["Skip Setup", "Warn Only", "Ignore"]` | Tindakan jika ada ERL/HTF IRL penghalang di depan `TP1` dengan jarak `< min_rr`: tolak setup, tampilkan `⚠ DOL Obs`, atau abaikan. |
| Batasi TP Terhadap Sisa ADR Harian | `cap_tp_adr` | Keduanya | `false` | `bool` | Memotong `TP1`/`TP2` agar tidak melebihi batas estimasi sisa ADR harian (`day_l + d_adr` / `day_h - d_adr`) dengan tag ` (ADR)`. |
| Periode Rata-Rata ADR (Hari) | `adr_len` | Keduanya | `14` | `int` `3..30` | Jumlah hari *lookback* untuk menghitung *Average Daily Range* (`d_adr`) untuk filter ADR (`Comp`/`SS`/`SM`) dan `cap_tp_adr` (`IS`/`IM`/`SS`/`SM`). |
| Timeframe CRT (Khusus Mode CRT) | `crt_tf` | Keduanya | `"60"` | `timeframe` | Timeframe *Candle Range Theory* yang menjadi acuan `TP1 50%` dan `TP2 CRT` pada mode `CRT Opposite Range`. |
| Filter Minimal R:R (Abaikan jika di bawah) | `min_rr` | Keduanya | `2.0` | `float` `1.0..5.0 (step 0.25)` | Ambang *Risk-to-Reward* minimum agar sinyal diterbitkan. |
| Cek Minimal R:R ke | `rr_basis` | Keduanya | `"TP1"` | `["TP1", "TP2"]` | Memilih apakah filter `min_rr` diukur terhadap `TP1` atau `TP2`. |
| Panjang Garis Plan Aktif ke Kanan (Bar, Lane 6..40) | `extend_bars` | Keduanya | `22` | `int` `6..40` | Panjang garis aktif `ENTRY`/`SL`/`TP1`/`TP2` ke kanan candle terakhir (dibatasi lane `6..40` agar tidak menabrak label `Compass` di lane `48+`). |

### Group 8 — `8. Tampilan Visual & Panel Checklist Live` (8 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Batas Riwayat Kalkulasi (Bar, 0 = Semua) | `max_bars_hist` | Keduanya | `1500` | `int` `0..10000` | Membatasi kalkulasi ke `N` bar terakhir untuk kecepatan chart (`0` = hitung seluruh bar tersedia di chart). |
| Auto Geser Kanan Anti-Tumpuk (Lane 6..40) | `auto_stagger` | `Single` | `true` | `bool` | Menggeser label ke kanan otomatis bila dua level harga berdekatan (`<= 0.45 × ATR`) agar teks tidak bertumpuk. |
| Jarak Geser Anti-Tumpuk (Bar) | `stagger_step` | `Single` | `6` | `int` `3..20` | Langkah geser (bar) tiap kali terjadi tabrakan label vertikal. |
| Tampilkan Panel Checklist & Rank *(IS)* / Tampilkan Panel Checklist Live MTF *(IM)* | `show_panel` | Keduanya | `true` | `bool` | Menampilkan/menyembunyikan tabel status (`COMPASS v3` / `TRIGGER v6.5` / `MTF TRIG v1.0`). |
| Posisi Panel | `tbl_pos_in` | Keduanya | `"Bottom Right"` | `["Bottom Right", "Bottom Left", "Top Right", "Top Left"]` | Posisi sudut tabel di chart agar panel Slot 1 & Slot 2 tidak saling menimpa. |
| Gaya Garis ENTRY | `sty_entry` | `Single` | `"Solid"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `ENTRY`. |
| Gaya Garis TP / SL | `sty_tp_sl` | `Single` | `"Dotted"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `SL`, `TP1`, dan `TP2`. |
| Ukuran Font | `font_sz` | Keduanya | `10` *(IS)* / `9` *(IM)* | `int` `7..16` *(IS)* / `7..14` *(IM)* | Ukuran font seluruh label chart dan sel tabel. |

### Warna Kustom — `Warna Anotasi & Visual` (24 Warna Dual-Theme) (24 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Turtle Soup (TS) | `col_ts` | Keduanya | `#ab47bc` | `color` | Warna garis & label `TS`, `TS+Disp`, `TS-2B`, dan `TS-2B+Disp`. |
| Sweep + Displace / Int Liq | `col_trig` | Keduanya | `#e65100` | `color` | Warna `Swp+Disp`, `Int SSL/BSL`, dan status tunggu MSS di panel. |
| IRL Tap / Entry / BE | `col_entry` | Keduanya | `#00838f` | `color` | Warna `IRL Tap`, garis `ENTRY`, pin `IN ✓`, garis/label `BE`, badge `UPG→`, dan baris `Quarter (SSMT)` panel `IM`. |
| Anotasi tCISD | `col_tcisd` | Keduanya | `#b45309` | `color` | Warna garis & label `tCISD (<TF>)`. |
| Anotasi iFVG | `col_ifvg` | Keduanya | `#1565c0` | `color` | Warna garis & label `iFVG (<TF>)`. |
| MSS Bullish | `col_mss_b` | Keduanya | `#089981` | `color` | Warna garis & label `MSS` arah Bullish. |
| MSS Bearish | `col_mss_s` | Keduanya | `#d32f2f` | `color` | Warna garis & label `MSS` arah Bearish. |
| SMT / SS Bullish | `col_smt_b` | Keduanya | `#00897b` | `color` | Warna garis & label SMT arah Bullish (`SS ✓`, `SMT BRK`, `MANIP`, `SMT`). |
| SMT / SS Bearish | `col_smt_s` | Keduanya | `#e53935` | `color` | Warna garis & label SMT arah Bearish. |
| Bullish Umum (HTF IRL+ / TP) | `col_bull` | Keduanya | `#089981` | `color` | Warna status OK, sinyal bullish, HTF IRL+, dan TP. |
| Bearish Umum (HTF IRL- / SL) | `col_bear` | Keduanya | `#f23645` | `color` | Warna status AVOID, sinyal bearish, HTF IRL-, dan SL. |
| Major ERL / Session | `col_erl` | Keduanya | `#1e5fd6` | `color` | Warna garis & label `ERL Sw H` / `ERL Sw L`. |
| Rank S / Profit | `col_rank_s` | Keduanya | `#008f39` | `color` | Warna label sinyal Rank `S` dan highlight Rank `S` di panel. |
| Warning / Counter-Bias / Prox | `col_warn` | Keduanya | `#c67c00` | `color` | Warna peringatan CAUTION, `[CB]` counter-bias, dan `PROX` SMT. |
| Netral / Invalid / Off | `col_neut` | Keduanya | `#606570` | `color` | Warna garis tersapu, status netral, dan item invalid/nonaktif. |
| Garis Horizontal PQ H | `col_pq_h` | Keduanya | `#e65100` | `color` | Warna garis & label `PQ H` (High kuarter sebelumnya) di chart utama. |
| Garis Horizontal PQ L | `col_pq_l` | Keduanya | `#00838f` | `color` | Warna garis & label `PQ L` (Low kuarter sebelumnya) di chart utama. |
| Quarter Q1 (Accumulation) | `col_q1` | Keduanya | `#1e88e5` | `color` | Warna kotak kuarter `Q1` (dan `Q1/1`) di sub-pane QT bawah. |
| Quarter Q2 (Manipulation) | `col_q2` | Keduanya | `#d97706` | `color` | Warna kotak kuarter `Q2` (dan `Q2/x`) di sub-pane QT bawah. |
| Quarter Q3 (Distribution) | `col_q3` | Keduanya | `#00897b` | `color` | Warna kotak kuarter `Q3` (dan `Q3/x`) di sub-pane QT bawah. |
| Quarter Q4 (Continuation / X) | `col_q4` | Keduanya | `#c62828` | `color` | Warna kotak kuarter `Q4` (dan `Q4/x`) di sub-pane QT bawah. |
| Panel: Background | `col_bg` | Keduanya | `color.new(#131722, 12)` | `color` | Warna latar belakang sel tabel. |
| Panel: Header | `col_hdr` | Keduanya | `color.new(#1e222d, 5)` | `color` | Warna latar belakang baris judul tabel. |
| Panel: Border | `col_brd` | Keduanya | `color.new(#363a45, 30)` | `color` | Warna bingkai dan garis pemisah tabel. |

### Group 9 — `9. Dynamic Alert & Webhook (Essential)` (5 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Aktifkan Dynamic Alert (Webhook / Telegram / Discord) | `en_dyn_alert` | Keduanya | `false` | `bool` | Mengaktifkan pengiriman pesan dinamis `alert()` sekali per penutupan bar (`freq_once_per_bar_close`). |
| Format Pesan Dynamic Alert | `alert_fmt` | Keduanya | `"Teks Rapi (Telegram/App)"` | `["Teks Rapi (Telegram/App)", "JSON (Webhook Bot)"]` | Memilih format pesan terstruktur siap baca untuk Telegram/Discord atau payload JSON ketat (nilai `na` menjadi `null`) untuk bot webhook. |
| Kirim Alert saat Limit Terisi (FILLED ✓) | `alert_on_fill` | Keduanya | `true` | `bool` | Mengirim alert dinamis ketika limit order `WAIT RETEST` tersentuh dan terisi. |
| Kirim Alert saat TP1 / BE Trigger | `alert_on_tp1` | Keduanya | `true` | `bool` | Mengirim alert dinamis saat `TP1` tercapai atau saat SL bergeser ke `BE (1:1 R)` / `TP1 HIT (BE)`. |
| Kirim Alert saat Selesai (TP2 / BE / SL) | `alert_on_exit` | Keduanya | `false` | `bool` | Mengirim alert penutupan akhir trade (`HIT TP2 ✓`, `HIT BE ✓`, `HIT SL ✗`, `MISSED`, `EXPIRED`, `INVALID`) memakai snapshot trade yang tersimpan. |

### Group 10 — `10. Guard Tambahan & SMT Replay (Essential)` (2 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Min Jarak SL (% Harga, 0 = Nonaktif, mis. 0.10) | `min_sl_pct` | Keduanya | `0.0` | `float` `0.0..2.0 (step 0.02)` | Lantai minimum jarak SL berbasis `%` harga (`0.0%` default di NASDAQ karena sudah memakai `min_sl_atr = 0.6`). |
| Timeframe Feed Data SMT (Solusi 10K Replay) | `smt_feed_tf` | `MTF` | `"Chart TF (Default)"` | `["Chart TF (Default)", "15m (~5.5 Bln)", "30m (~10.5 Bln)", "60m (~21 Bln, 1H/4H)"]` | Meminta data `Comp1`/`Comp2` pada TF lebih tinggi (`15m`/`30m`/`60m`) agar batas `5K/10K` bar TradingView Essential tetap mengaktifkan SMT berbulan-bulan ke belakang saat backtest/replay di `M5`. |

### Group 11 (Khusus MTF) — `11. Multi-TF Alignment (MSS M15>M5>M3 + LTF Sweep Fallback)` (8 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Aktifkan MSS Timeframe M15 (Prioritas 1) | `en_mss_m15` | `MTF` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M15` (prioritas tertinggi bila terjadi bersamaan di satu bar). |
| Aktifkan MSS Timeframe M5 (Prioritas 2) | `en_mss_m5` | `MTF` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M5` (aktif saat chart `<= M5`). |
| Aktifkan MSS Timeframe M3 (Prioritas 3, Chart <= M3) | `en_mss_m3` | `MTF` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M3` (aktif hanya saat chart `<= M3`). |
| Izinkan Fallback Sweep/TS dari M5 (untuk MSS M15) | `en_swp_m5` | `MTF` | `true` | `bool` | Mengizinkan sapuan internal yang terjadi di `M5` memicu `MSS M15`. |
| Izinkan Fallback Sweep/TS dari M3 (untuk MSS M15/M5) | `en_swp_m3` | `MTF` | `true` | `bool` | Mengizinkan sapuan internal di `M3` (via bucketing intrabar 1m) memicu `MSS M15` atau `M5`. |
| Izinkan Fallback Sweep/TS dari M1 (untuk MSS M15/M5/M3) | `en_swp_m1` | `MTF` | `true` | `bool` | Mengizinkan sapuan/TS di `M1` (`TS (M1)`) melalui `request.security_lower_tf("1")` memicu `MSS M15/M5/M3`. |
| Auto-Upgrade Limit WAIT RETEST ke MSS TF Lebih Besar | `en_htf_auto_upgrade` | `MTF` | `true` | `bool` | Otomatis meng-upgrade limit `WAIT RETEST` dari TF lebih rendah ke TF MSS lebih tinggi searah bias (`UPG→<TF>`). |
| Ambang Peringatan Sync LTF 1m (%) | `ltf_min_sync_warn` | `MTF` | `80.0` | `float` `10.0..100.0 (step 5.0)` | Batas `%` cakupan data intrabar 1m pada `MTF Engine` / baris 21 dashboard sebelum indikator warna berubah kuning/merah. |

### Group 11 (`Single`) / Group 12 (`MTF`) — `Buffer Entry tCISD / iFVG` (2 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Mode Buffer Entry tCISD/iFVG | `conf_ent_buf_mode` | Keduanya | `"Off"` | `["Off", "Points", "Ticks", "ATR Fraction"]` | Menggeser harga *limit entry* `tCISD` / `iFVG` sedikit ke arah harga saat ini (di-clamp aman agar tidak melewati `close - mintick`) supaya lebih mudah terisi (*fill*). |
| Nilai Buffer Entry tCISD/iFVG (XAU: 1.0 = 10 Pips) | `conf_ent_buf_val` | Keduanya | `0.0` | `float` `0.0..200.0 (step 0.1)` | Besaran geseran harga limit sesuai `conf_ent_buf_mode` (`0.0` / `Off` default di NASDAQ). |

### Group 12 (`Single`) / Group 13 (`MTF`) — `Kotak Quarter Horizontal (Verifikasi SSMT)` (7 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Tampilkan Daily Cycle (6H: Q1 Asia / Q2 LDN / Q3 NY / Q4 PM) | `show_qt_daily` | Keduanya | `true` | `bool` | Menampilkan baris kuarter harian 6-jam di sub-pane QT bawah (`TF <= 6H`). |
| Tampilkan 90-Min Cycle (Q1-Q4 per Sesi — SSMT) | `show_qt_90m` | Keduanya | `true` | `bool` | Menampilkan baris kuarter 90-menit di sub-pane QT bawah (`TF <= 90m`). |
| Tampilkan Micro Cycle (22.5m: Q1/1..Q4/4, TF <= M15) | `show_qt_micro` | Keduanya | `true` | `bool` | Menampilkan baris sub-kuarter 22.5 menit di sub-pane QT bawah (`TF <= M15`). |
| Tampilkan Weekly Cycle (Sen=Q1..Kam=Q4) | `show_qt_weekly` | Keduanya | `false` | `bool` | Menampilkan baris kuarter mingguan (`Q1..Q4`, `Fri`, `Other`) di sub-pane QT bawah. |
| Tampilkan Label Q1-Q4 di Kotak Quarter | `show_qt_lbl` | Keduanya | `true` | `bool` | Menampilkan teks label di dalam setiap kotak kuarter sub-pane QT bawah. |
| Garis Horizontal PQ H / PQ L di Chart Utama (SSMT) | `show_q_hl` | Keduanya | `true` | `bool` | Menggambar garis `PQ H` dan `PQ L` (High/Low kuarter sebelumnya) di chart utama (`force_overlay=true` di indikator). |
| Siklus Garis PQ H / PQ L (Chart Utama) | `q_hl_cycle` | Keduanya | `"90m"` | `["90m", "Daily (6H)", "1H", "4H"]` | Menentukan durasi siklus acuan untuk garis `PQ H / PQ L` dan baris `Quarter (SSMT)` panel `IM`. |

### Group 13 (`Single`) / Group 14 (`MTF`) — `Anotasi On-Track & Anti-Hapus` (2 Input)

| Setting (UI TradingView) | Variabel | Cakupan | Default NASDAQ | Tipe / Opsi / Range | Pengaruh Langsung |
| :--- | :--- | :---: | :--- | :--- | :--- |
| Minimal Bar ke Belakang (Anotasi On-Track) | `min_annot_bars` | Keduanya | `500` | `int` `50..3000 (step 50)` | Rentang minimum bar ke belakang dari bar terakhir tempat seluruh anotasi *on-track* (`TS`, `Sweep`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`, dan QT) direkam secara permanen. |
| Maks Garis/Label Struktur On-Track (Ring-Buffer) | `max_ontrack_vis` | Keduanya | `180` | `int` `40..220 (step 20)` *(IS)* / `40..200 (step 20)` *(IM)* | Kapasitas FIFO ring-buffer pasangan garis+label *on-track* agar tidak melampaui limit `500` objek TradingView. |

---

## 3. Cheat Sheet 1 Menit ("Mau Hasil Apa → Ubah Opsi Mana")

| Tujuan / Kasus Penggunaan di NASDAQ | Skrip | Opsi yang Diubah & Nilai Rekomendasi |
| :--- | :---: | :--- |
| **Matikan Early Entry (wajib tunggu MSS penuh)** | Keduanya | `early_mode = "Off (Wajib MSS)"` |
| **Izinkan sinyal `PROX` ikut memberi poin tanpa tunggu `MANIP`/`SMT BRK`** | Keduanya | `strict_close_prox = false` *(kurang ketat, gunakan hanya untuk observasi)* |
| **Ubah aksi micro-SL dari perluas ke skip** | Keduanya | `min_sl_action = "Skip Setup"` (dan opsional `min_sl_pct = 0.08`) |
| **Aktifkan buffer entry `tCISD/iFVG` agar limit indeks lebih sering fill** | Keduanya | `conf_ent_buf_mode = "Points"` (atau `"ATR Fraction"`), naikkan `conf_ent_buf_val` |
| **Perpanjang jangkauan histori Triad SMT di M5 (Essential)** | MTF | `smt_feed_tf = "30m (~10.5 Bln)"` *(4H/1H/90m)* atau `"60m (~21 Bln, 1H/4H)"` |
| **Sembunyikan semua sapuan lawan bias `[CB]`** | Keduanya | `counter_swp_mode = "Off (Bias Saja)"` |
| **Tampilkan setup Rank B ke atas** | Keduanya | `min_rank_in = "B (Min 3/5)"` |
| **Aktifkan notifikasi Telegram / JSON Webhook** | Keduanya | `en_dyn_alert = true`, `alert_fmt = "JSON (Webhook Bot)"` / `"Teks Rapi (Telegram/App)"` |
| **Chart terasa lambat / objek penuh** | Keduanya | Turunkan `max_bars_hist` (`800–1200`) / `max_ontrack_vis` (`100–140`), atau `bt_compact_hist = true` (`Single`) |
