# Bagian 2 — Referensi 100% Opsi Input & Kalibrasi (`NASDAQ 01 Compass`)

## 1. Ringkasan Kalibrasi Bawaan NASDAQ (`01_compass_nasdaq.pine`)

| Kategori | Kalibrasi Terkunci NASDAQ (`pairs/nasdaq/preset.yaml`) | Alasan Khusus Indeks AS |
| :--- | :--- | :--- |
| **Gatekeeper ADR & Jumat** | `adr_avoid_pct = 100.0` (`CAUTION`), `avoid_fri_pm = true` (`fri_pm_hour = 12` NY) | Indeks AS sering mengalami *trend day* melebihi 100% ADR sehingga ADR diset `CAUTION`; blokir Jumat dimulai `12:00 NY` (saat Lunch). |
| **Seek & Destroy** | `sd_pd_mode = "AVOID"`, `sd_asia_mode = "CAUTION"` (`sd_asia_min_adr = 20.0%`) | Sapuan 2 sisi `PDH+PDL` menghentikan entri harian; sapuan 2 sisi Asia dianggap S&D bila range Asia `>= 20.0%` ADR. |
| **Kill Zones & Macros** | `LDN` (`0200-0500`), `NY AM` (`0830-1100`), **`NY PM` (`1330-1600`)**, **`Macros` ON**; `Asia` & `LDNC` **OFF** | Mengikuti jam aktif saham & futures AS (`08:30` Macro, `09:30` Cash Open, serta sesi penutupan NY PM). |
| **Session Open, Gap & RTH** | `show_open_0830`, `show_open_0930`, `show_nwog_ndog`, `show_nypm_hl`, `show_prev_rth` **ON**; `08:20 O` **OFF** | Memetakan seluruh level acuan utama indeks: `09:30 O`, `NWOG/NDOG`, `NY PM H/L`, dan `Prev RTH H/L (09:30-16:00 NY)`. |
| **Silver Bullet & Lane** | `sb_scope = "Ikuti KZ Aktif"`, `ext_erl_base = 48` | Ketiga jendela Silver Bullet (`03`, `10`, `14` NY) atau `LDN`/`NY PM` aktif selaras dengan KZ indeks; label di lane kanan `48+`. |

---

## 2. Tabel Lengkap Seluruh 64 Input `01_compass_nasdaq.pine` (Urutan TradingView Settings)

> Seluruh **64/64 variabel input** dari `core/compass_map.pine` di bawah ini menampilkan nilai default **aktual milik `pairs/nasdaq/01_compass_nasdaq.pine`**.

### 1. Daily AVOID Filter (Proteksi Akun Funded) (11 Input)

| Setting (UI TradingView) | Variabel | Default NASDAQ | Tipe / Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- |
| Mode Red Folder News (Kunci AVOID: CPI / NFP / FOMC) | `manual_news_avd` | `false` | `bool` | Mengunci status harian menjadi `AVOID: NEWS (MANUAL)` sehingga Gatekeeper memblokir entri baru. |
| Periode Rata-Rata ADR (Hari) | `adr_len` | `14` | `int` `3..30` | Jumlah hari *lookback* untuk menghitung *Average Daily Range* (`d_adr`) untuk filter ADR (`Comp`/`SS`/`SM`) dan `cap_tp_adr` (`IS`/`IM`/`SS`/`SM`). |
| Ambang ADR Exhausted (%) | `adr_avoid_pct` | `100.0` *(Core: `85.0`)* | `float` `50.0..150.0 (step 5.0)` | Ambang `%` rentang hari ini terhadap `ADR` (`100.0%` default NASDAQ, memicu `CAUTION`). |
| Mode Filter ADR Exhausted | `adr_mode` | `"CAUTION"` *(Core: `"AVOID"`)* | `["AVOID", "CAUTION", "Off"]` | Menentukan apakah tembus `adr_avoid_pct` menghentikan trading (`AVOID`), memberi peringatan (`CAUTION`), atau dimatikan. |
| Mode S&D Prev Day (Sweep PDH + PDL) | `sd_pd_mode` | `"AVOID"` | `["AVOID", "CAUTION", "Off"]` | Tindakan saat hari ini sudah menyapu kedua sisi `PDH` dan `PDL` (*Seek & Destroy* harian). |
| Mode S&D Asia (Sweep Asia H + Asia L) | `sd_asia_mode` | `"CAUTION"` | `["AVOID", "CAUTION", "Off"]` | Tindakan setelah sesi Asia selesai dan kedua sisi `Asia H` & `Asia L` sudah tersapu di hari trading yang sama. |
| Min Range Asia untuk S&D (% ADR) | `sd_asia_min_adr` | `20.0` *(Core: `15.0`)* | `float` `0.0..60.0 (step 2.5)` | Lebar minimum sesi Asia (`% ADR`, default NASDAQ `20.0%`) agar sapuan 2-sisi Asia dianggap *Seek & Destroy*. |
| AVOID Jumat Sore | `avoid_fri_pm` | `true` | `bool` | Mengaktifkan pemblokiran `AVOID` setiap hari Jumat mulai jam `fri_pm_hour`. |
| Jam Mulai AVOID Jumat Sore (NY) | `fri_pm_hour` | `12` *(Core: `11`)* | `int` `8..16` | Jam New York mulai aktifnya blokir Jumat sore (`12:00 NY` default NASDAQ). |
| Peringatan CAUTION jika Kemarin Ekspansi (> Ambang ADR) | `warn_post_exp` | `true` | `bool` | Menampilkan `CAUTION: POST-EXP` di panel `Compass` bila rentang hari kemarin melebihi `post_exp_pct`. |
| Ambang Ekspansi Kemarin (% ADR) | `post_exp_pct` | `150.0` | `float` `110.0..250.0 (step 10.0)` | Ambang `% ADR` hari kemarin untuk memicu peringatan hari pasca-ekspansi (*consolidation risk*). |

### 2. Kill Zones, Silver Bullet & ICT Macros (Waktu New York) (15 Input)

| Setting (UI TradingView) | Variabel | Default NASDAQ | Tipe / Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- |
| Tampilkan Shading Background Kill Zone | `show_kz_bg` | `true` | `bool` | Menggambar *background tint* transparan pada jendela Kill Zone, Silver Bullet, dan ICT Macro yang aktif. |
| Tandai Label Awal Kill Zone di Chart | `show_kz_lbl` | `true` | `bool` | Menggambar label teks (`ASIA KZ`, `LDN KZ`, `NY AM`, `LDN CLS`, `NY PM`) di atas bar pembuka tiap sesi. |
| Aktifkan Asia Kill Zone | `en_asia_kz` | `false` *(Core: `true`)* | `bool` | Mengaktifkan jendela waktu Asia KZ (`Comp` hanya shading/status; `IS`/`IM` tandai `KZ✓`; `SS`/`SM` izinkan entri bila Gatekeeper aktif). |
| Jam Asia KZ (NY) | `sess_asia` | `"2000-0000"` | `session` | Rentang jam New York untuk Asia Kill Zone dan pelacakan `Asia H/L`. |
| Aktifkan London Kill Zone | `en_ldn_kz` | `true` | `bool` | Mengaktifkan jendela London KZ. |
| Jam London KZ (NY) | `sess_ldn` | `"0200-0500"` | `session` | Rentang jam New York untuk London KZ dan pelacakan `LDN H/L`. |
| Aktifkan NY AM Kill Zone | `en_ny_kz` | `true` | `bool` | Mengaktifkan jendela NY AM KZ. |
| Jam NY AM KZ (NY) | `sess_ny` | `"0830-1100"` *(Core: `"0700-1000"`)* | `session` | Rentang jam New York untuk NY AM KZ dan pelacakan `NY H/L`. |
| Aktifkan London Close KZ | `en_ldnc_kz` | `false` *(Core: `true`)* | `bool` | Mengaktifkan jendela London Close KZ. |
| Jam London Close KZ (NY) | `sess_ldnc` | `"1000-1200"` | `session` | Rentang jam New York untuk London Close KZ (`LDNC`). |
| Aktifkan NY PM Kill Zone (Index 13:30-16:00 NY) | `en_nypm_kz` | `true` *(Core: `false`)* | `bool` | Mengaktifkan jendela NY PM KZ serta pelacakan `NY PM H/L` sebagai ERL aktif. |
| Jam NY PM KZ (NY) | `sess_nypm` | `"1330-1600"` | `session` | Rentang jam New York untuk NY PM KZ. |
| Deteksi Silver Bullet (03-04, 10-11, 14-15 NY) | `en_sb` | `true` | `bool` | Mengaktifkan deteksi jendela *Silver Bullet* (`03:00–04:00`, `10:00–11:00`, `14:00–15:00 NY`). |
| Cakupan Silver Bullet | `sb_scope` | `"Ikuti KZ Aktif"` | `["Ikuti KZ Aktif", "Semua 3 SB (03, 10, 14 NY)"]` | `Ikuti KZ Aktif`: SB hanya aktif jika sesi induknya (`LDN`/`NY`/`LDNC`/`NYPM`) aktif; `Semua 3 SB`: aktifkan ketiganya independen. |
| Deteksi ICT Macros (09:50, 10:50, 13:50, 15:15 NY) | `en_macros` | `true` *(Core: `false`)* | `bool` | Mengaktifkan 4 jendela algoritma makro NY (`09:50–10:10`, `10:50–11:10`, `13:50–14:10`, `15:15–15:45 NY`). |

### 3. External Liquidity (ERL), Session Open & PO3 (16 Input)

| Setting (UI TradingView) | Variabel | Default NASDAQ | Tipe / Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- |
| Active Only (Hapus Garis ERL Jika Sudah Tersapu) | `active_only` | `true` | `bool` | Jika `true`, garis ERL yang sudah tersapu dihapus; jika `false`, berubah menjadi garis *dotted* redup bertag `x <ERL>`. |
| Tampilkan True Day Open (TDO 00:00 NY) | `show_tdo` | `true` | `bool` | Menampilkan garis `TDO` (`00:00 NY`) untuk referensi *Premium/Discount* PO3. |
| Tampilkan 08:20 NY Open (COMEX Gold) | `show_open_0820` | `false` *(Core: `true`)* | `bool` | Menampilkan garis `08:20 O` (pembukaan COMEX Gold; hanya pada TF `<= 10m`). |
| Tampilkan 08:30 NY Open (US Macro / News) | `show_open_0830` | `true` | `bool` | Menampilkan garis `08:30 O` (rilis berita makro AS; TF `<= 30m`). |
| Tampilkan 09:30 NY Open (Equity Cash Open) | `show_open_0930` | `true` *(Core: `false`)* | `bool` | Menampilkan garis `09:30 O` (pembukaan saham/indeks AS; TF `<= 30m`). |
| Tampilkan NWOG (Weekly Open) & NDOG (Daily Open) | `show_nwog_ndog` | `true` *(Core: `false`)* | `bool` | Menampilkan level gap pembukaan mingguan (`NWOG`) dan harian (`NDOG`). |
| Tampilkan PWH / PWL (Prev Week) | `show_pw` | `true` | `bool` | Menampilkan garis *Previous Week High / Low*. |
| Tampilkan PDH / PDL (Prev Day) | `show_pd` | `true` | `bool` | Menampilkan garis *Previous Day High / Low*. |
| Tampilkan Asia High / Low | `show_asia_hl` | `true` | `bool` | Menampilkan garis `Asia H` / `Asia L` setelah sesi Asia tutup. |
| Tampilkan London High / Low | `show_ldn_hl` | `true` | `bool` | Menampilkan garis `LDN H` / `LDN L` setelah sesi London tutup. |
| Tampilkan NY AM High / Low | `show_ny_hl` | `true` | `bool` | Menampilkan garis `NY H` / `NY L` setelah sesi NY AM tutup. |
| Tampilkan NY PM High / Low | `show_nypm_hl` | `true` *(Core: `false`)* | `bool` | Menampilkan garis `NY PM H` / `NY PM L` setelah sesi NY PM tutup. |
| Tampilkan Prev RTH High / Low (09:30-16:00 NY) | `show_prev_rth` | `true` *(Core: `false`)* | `bool` | Menampilkan garis `RTH H` / `RTH L` sesi reguler ekuitas AS hari sebelumnya. |
| Jarak Label ERL ke Kanan (Bar, Anti-Tumpuk Indikator 2) | `ext_erl_base` | `48` | `int` `4..120` | Offset horizontal dasar label `Compass` di kanan candle terakhir (lane `48+` agar tidak menabrak label `Trigger` di lane `6..40`). |
| Auto Geser Kanan Anti-Tumpuk Label ERL | `auto_stagger` | `true` | `bool` | Menggeser label ke kanan otomatis bila dua level harga berdekatan (`<= 0.45 × ATR`) agar teks tidak bertumpuk. |
| Jarak Geser Anti-Tumpuk (Bar) | `stagger_step` | `7` | `int` `3..25` | Langkah geser (bar) tiap kali terjadi tabrakan label vertikal. |

### 4. Tampilan Visual (Garis 1px & Font 10) (22 Input)

| Setting (UI TradingView) | Variabel | Default NASDAQ | Tipe / Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- |
| Tampilkan Panel Funded Compass | `show_panel` | `true` | `bool` | Menampilkan/menyembunyikan tabel status (`COMPASS v3` / `TRIGGER v6.5` / `MTF TRIG v1.0`). |
| Posisi Panel | `tbl_pos_in` | `"Top Right"` | `["Top Right", "Top Left", "Bottom Right", "Bottom Left"]` | Posisi sudut tabel di chart agar panel Slot 1 & Slot 2 tidak saling menimpa. |
| Ukuran Font | `font_sz` | `10` | `int` `7..16` | Ukuran font seluruh label chart dan sel tabel. |
| Warna OK / Bullish | `col_bull` | `#089981` | `color` | Warna status OK, sinyal bullish, HTF IRL+, dan TP. |
| Warna AVOID / Bearish | `col_bear` | `#f23645` | `color` | Warna status AVOID, sinyal bearish, HTF IRL-, dan SL. |
| Warna Caution / Wait | `col_warn` | `#ffb300` | `color` | Warna peringatan CAUTION, `[CB]` counter-bias, dan `PROX` SMT. |
| Warna Garis TDO (PO3) | `col_tdo` | `#b2b5be` | `color` | Warna garis `TDO`. |
| Warna Garis 08:20 / 08:30 / 09:30 Open | `col_open` | `#ffd54f` | `color` | Warna garis anchor jam buka NY. |
| Warna Garis NWOG / NDOG | `col_gap` | `#9575cd` | `color` | Warna garis `NWOG` dan `NDOG`. |
| Warna Garis PWH / PWL | `col_pw` | `#ab47bc` | `color` | Warna garis `PWH` dan `PWL`. |
| Warna Garis PDH / PDL | `col_pd` | `#2962ff` | `color` | Warna garis `PDH` dan `PDL`. |
| Warna Asia KZ & H/L | `col_asia` | `#26c6da` | `color` | Warna shading, label, dan H/L Asia. |
| Warna London KZ & H/L | `col_ldn` | `#42a5f5` | `color` | Warna shading, label, dan H/L London. |
| Warna NY AM KZ & H/L | `col_ny` | `#ff9800` | `color` | Warna shading, label, dan H/L NY AM. |
| Warna London Close KZ | `col_ldnc` | `#ec407a` | `color` | Warna shading dan label London Close. |
| Warna NY PM KZ & H/L | `col_nypm` | `#ab47bc` | `color` | Warna shading, label, dan H/L NY PM. |
| Warna Prev RTH H/L | `col_rth` | `#66bb6a` | `color` | Warna garis `RTH H` dan `RTH L`. |
| Warna ICT Macro Highlight | `col_macro` | `#00bcd4` | `color` | Warna shading jendela ICT Macro. |
| Warna Neutral / Swept | `col_neut` | `#787b86` | `color` | Warna garis tersapu, status netral, dan item invalid/nonaktif. |
| Background Panel | `col_bg` | `color.new(#131722, 12)` | `color` | Warna latar belakang sel tabel. |
| Background Header | `col_hdr` | `color.new(#1e222d, 5)` | `color` | Warna latar belakang baris judul tabel. |
| Warna Border | `col_brd` | `color.new(#363a45, 30)` | `color` | Warna bingkai dan garis pemisah tabel. |

---

## 3. Cheat Sheet 1 Menit ("Mau Hasil Apa → Ubah Opsi Mana")

| Tujuan / Kasus Penggunaan di NASDAQ | Opsi yang Diubah | Nilai Rekomendasi |
| :--- | :--- | :--- |
| **Kunci `AVOID` manual saat FOMC / CPI / NFP** | `manual_news_avd` | `true` |
| **Jadikan `ADR >= 100%` sebagai blokir keras (`AVOID`)** | `adr_mode` | `"AVOID"` |
| **Lihat garis ERL/RTH yang sudah tersapu (`x RTH H`, dll.)** | `active_only` | `false` |
| **Kurangi kepadatan garis makro di chart (`NWOG/NDOG`/`Prev RTH`)** | `show_nwog_ndog`, `show_prev_rth` | `false` |
| **Aktifkan juga shading sesi Asia (`20:00-00:00 NY`)** | `en_asia_kz` | `true` |
| **Sembunyikan shading background Kill Zone/Macros (hanya panel)** | `show_kz_bg` | `false` |
| **Geser label ERL lebih jauh ke kanan bila menumpuk** | `ext_erl_base`, `stagger_step` | `56` / `8` |
| **Pindah panel `COMPASS v3` ke sudut kiri atas** | `tbl_pos_in` | `"Top Left"` |
