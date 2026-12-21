# Bagian 1 — Panduan Operasional & Referensi Anotasi (`NASDAQ 01 Compass`)

## 1. Peran Skrip & Cara Pasang di TradingView

- **File Bundle**: `pairs/nasdaq/01_compass_nasdaq.pine` (`shorttitle="NQ.Comp"`, versi **Compass v3**, `overlay=true`, `5/40` `request.security`).
- **Instrumen Target**: **`OANDA:NAS100USD`** (Indeks NASDAQ-100, zona waktu **`America/New_York`**).
- **Peran di Chart**: Bertindak sebagai **Slot 1 (Peta Makro & Gatekeeper Harian Indeks AS)**. Seluruh filter Gatekeeper (*ADR Exhausted*, *Seek & Destroy*, *NY Lunch*, *Rollover*, *Jumat Sore*) serta peta level makro indeks (`Prev RTH H/L`, `08:30 O`, `09:30 O`, `NWOG/NDOG`, `NY PM H/L`, `ICT Macros`) dipusatkan di Script 1 agar chart **Slot 2 (`02_trigger`)** fokus penuh pada eksekusi dan **GxT Triad SMT**.
- **Tata Letak Anti-Tabrakan dengan Slot 2**:
  - **Panel `COMPASS v3`**: Posisi default **`Top Right`** (panel `02_trigger` berada di `Bottom Right`).
  - **Label Garis ERL**: Diletakkan pada lane kanan **`48+` bar** (`ext_erl_base = 48`) dengan `auto_stagger = true` (`stagger_step = 7`), menjaga jarak aman dari lane `6..40` milik `02_trigger`.
- **Langkah Pasang**:
  1. Buka chart **`OANDA:NAS100USD`** (disarankan `M5` / `M15` untuk eksekusi harian).
  2. Salin isi `pairs/nasdaq/01_compass_nasdaq.pine` ke **Pine Editor** → klik **Add to chart**.
  3. Klik **Settings → Defaults → Reset settings** setiap kali mengganti/memperbarui skrip agar seluruh preset NASDAQ aktif penuh.

---

## 2. Workflow Cek Harian Sebelum Entry (NASDAQ)

Jalankan urutan 5 langkah berikut sebelum mengeksekusi sinyal dari `02_trigger`:

| Urutan | Fokus Pengecekan | Baca di Panel / Chart | Aturan Keputusan Khusus NASDAQ |
| :---: | :--- | :--- | :--- |
| **1** | **Gatekeeper Harian** | Baris `COMPASS v3`, `Daily Filter`, `Seek & Dest`, `ADR (14D)` | Pada NASDAQ, **`ADR >= 100%`** bersikap **`CAUTION`** (bukan `AVOID` langsung karena indeks sering mengalami hari tren berlanjut). **Wajib STOP entri baru** jika `AVOID: S&D (PDH+PDL)`, `AVOID: FRI >= 12:00 NY`, `AVOID: NEWS (MANUAL)`, `AVOID (NY LUNCH)` (`12:00–13:30 NY`), atau `AVOID (ROLLOVER)` (`16:00–18:00 NY`). `S&D Asia` memberi `CAUTION` jika range sesi Asia `>= 20%` ADR (`sd_asia_min_adr = 20.0`, sesuai `preset.yaml` NASDAQ). |
| **2** | **PO3, TDO & Opening Gaps** | Baris `PO3 (TDO)` & garis `TDO`, `NWOG`, `NDOG`, `09:30 O` | Cek posisi harga terhadap **`TDO` (`00:00 NY`)** serta gap pembukaan **`NWOG` / `NDOG`** dan **`09:30 O` (Equity Cash Open)**. Pembukaan tunai 09:30 NY sering melakukan *judas sweep* terhadap `08:30 O` atau `NDOG` sebelum ekspansi searah bias. |
| **3** | **HTF Bias (`D / 4H / 1H`)** | Baris `HTF Bias` | Pastikan minimal `4H` dan `1H` searah (`D` ikut mendukung jauh lebih baik). Tag `[D≠4H]` atau `[4H≠1H]` menandakan transisi atau konsolidasi indeks. |
| **4** | **Peta ERL Indeks** | Baris `ERL Atas` / `ERL Bawah` & garis chart | Prioritaskan likuiditas khas indeks: **`RTH H/L` (`09:30–16:00 NY` hari lalu)**, **`PDH/PDL`**, **`PWH/PWL`**, **`LDN H/L`**, **`NY H/L`**, dan **`NY PM H/L`** sebagai pemicu sweep atau target `DOL`. |
| **5** | **Kill Zone & ICT Macros** | Baris `Kill Zone` & shading/label sesi | Fokus pada 3 jendela indeks aktif: **London (`02:00–05:00 NY`)**, **NY AM (`08:30–11:00 NY` — `08:30 O` + `09:30 O`)**, dan **NY PM (`13:30–16:00 NY`)**, plus **ICT Macros ON** (`09:50`, `10:50`, `13:50`, `15:15 NY`). `Asia KZ` dan `LDN Close` dimatikan secara default di NASDAQ. |

---

## 3. Daftar Lengkap Anotasi Chart (`01_compass_nasdaq.pine`)

| Anotasi / Elemen Chart | Status Default NASDAQ | Gaya & Warna Default | Kondisi Muncul & Arti Operasional |
| :--- | :---: | :--- | :--- |
| `TDO` | **ON** (`show_tdo=true`) | Garis *Dashed* 1px (`#b2b5be`) | **True Day Open (`00:00 NY`)**; acuan *Discount* (bawah `TDO`) dan *Premium* (atas `TDO`) untuk Power of 3 intraday. |
| `08:20 O` | **OFF** (`show_open_0820=false`) | Garis *Dotted* 1px (`#ffd54f`) | Pembukaan COMEX Gold (`08:20 NY`); dimatikan default di NASDAQ karena tidak relevan bagi indeks saham AS. |
| `08:30 O` | **ON** (`show_open_0830=true`) | Garis *Dotted* 1px (`#ffd54f`) | **US Macro / News Open (`08:30 NY`)**; awal sesi NY AM Index dan jam rilis berita ekonomi AS (`CPI`/`NFP`, tampil di TF `<= 30m`). |
| `09:30 O` | **ON** (`show_open_0930=true`) | Garis *Dashed* 1px (`#ffd54f`) | **Equity Cash Open (`09:30 NY`)**; level jangkar paling krusial untuk NASDAQ saat pembukaan bursa saham NYSE/NASDAQ (tampil di TF `<= 30m`). |
| `NWOG` / `NDOG` | **ON** (`show_nwog_ndog=true`) | Garis *Dotted* 1px (`#9575cd`) | **New Week Opening Gap** (`NWOG`) & **New Day Opening Gap** (`NDOG`); magnet harga dan zona keseimbangan utama indeks AS. |
| `PWH` / `PWL` | **ON** (`show_pw=true`) | Garis *Solid* 1px (`#ab47bc`) | **Previous Week High / Low**; batas likuiditas mingguan eksternal utama. |
| `PDH` / `PDL` | **ON** (`show_pd=true`) | Garis *Solid* 1px (`#2962ff`) | **Previous Day High / Low**; jika keduanya tersapu di hari yang sama, Gatekeeper memicu `AVOID: S&D (PDH+PDL)`. |
| `Asia H` / `Asia L` | **ON** (`show_asia_hl=true`) | Garis *Dashed* 1px (`#26c6da`) | High/Low sesi Asia (`20:00–00:00 NY`); tetap dilacak garisnya sebagai target likuiditas meskipun `Asia KZ` OFF untuk entri. |
| `LDN H` / `LDN L` | **ON** (`show_ldn_hl=true`) | Garis *Dashed* 1px (`#42a5f5`) | High/Low sesi London (`02:00–05:00 NY`); digambar setelah sesi London tutup. |
| `NY H` / `NY L` | **ON** (`show_ny_hl=true`) | Garis *Dashed* 1px (`#ff9800`) | High/Low sesi NY AM Index (`08:30–11:00 NY`); penting untuk referensi *sweep* atau kelanjutan di sesi **NY PM**. |
| `NY PM H` / `NY PM L` | **ON** (`show_nypm_hl=true`) | Garis *Dashed* 1px (`#ab47bc`) | High/Low sesi **NY PM (`13:30–16:00 NY`)** dari sesi sebelumnya; aktif default di NASDAQ. |
| `RTH H` / `RTH L` | **ON** (`show_prev_rth=true`) | Garis *Solid* 1px (`#66bb6a`) | **Prev RTH High / Low (`09:30–16:00 NY`)**; likuiditas sesi tunai reguler indeks AS hari kemarin (aktif default di NASDAQ). |
| `x <ERL>` *(mis. `x RTH H`, `x PDH`)* | Muncul jika `active_only=false` | Garis *Dotted* redup (`#787b86`) | Level ERL yang **sudah tersapu** harga hari ini. Saat `active_only=true` (default), garis ERL tersapu otomatis dihapus dari chart. |
| Shading & Label `LDN KZ`, `NY AM`, `NY PM` (`ASIA KZ` & `LDN CLS` OFF) | `LDN KZ`, `NY AM`, `NY PM` **ON** | Shading transparan (`93%`) + label di atas bar pembuka sesi (`show_kz_bg`, `show_kz_lbl`) | Menandai Kill Zone aktif NASDAQ: `LDN KZ` (`02:00–05:00 NY`, `#42a5f5`), `NY AM` (`08:30–11:00 NY`, `#ff9800`), dan `NY PM` (`13:30–16:00 NY`, `#ab47bc`). |
| Shading `Silver Bullet` & `ICT Macros` | `LDN SB`, `NY AM SB`, `NY PM SB` & `ICT Macros` **ON** | Shading kuning `#ffb300` (`91%`) untuk SB; cyan `#00bcd4` (`91%`) untuk Macro | **Silver Bullet** (`03–04`, `10–11`, `14–15 NY`) dan 4 jendela **ICT Macros** (`09:50–10:10`, `10:50–11:10`, `13:50–14:10`, `15:15–15:45 NY`) aktif penuh secara default pada NASDAQ. |
| Zona `NY LUNCH` & `ROLLOVER` | Selalu dipantau (`12:00–13:30` & `16:00–18:00 NY`) | Shading redup abu `#787b86` (`95%`) + status merah panel | Menandai jendela istirahat makan siang NYSE (`AVOID (NY LUNCH)`) dan penutupan indeks/rollover (`AVOID (ROLLOVER)`). |

---

## 4. Referensi Lengkap 9 Baris Panel `COMPASS v3`

Panel `COMPASS v3` (`2 × 9` sel, posisi default **`Top Right`**) menampilkan izin trading Gatekeeper dan konteks makro NASDAQ real-time.

| Baris | Label Kiri | Seluruh Variasi Nilai Kolom Kanan & Kondisi Pemicu |
| :---: | :--- | :--- |
| **0** | `COMPASS v3` | **`TRADE OK`** (hijau: di dalam KZ/Macro aktif, tanpa `AVOID`/`CAUTION`), **`TRADE (CAUTION)`** (kuning: di dalam KZ aktif, ada peringatan `CAUTION` seperti `ADR >= 100%` atau `S&D Asia`), **`AVOID TODAY`** (merah: Gatekeeper harian memblokir entri), **`AVOID (NY LUNCH)`** (merah: `12:00–13:30 NY`), **`AVOID (ROLLOVER)`** (merah: `16:00–18:00 NY`), **`HTF VIEW`** / **`HTF (CAUTION)`** (chart di TF `> 1H`), **`WAIT KZ`** (abu: di luar KZ/Macro pada TF `<= 1H`). |
| **1** | `Daily Filter` | **`CLEAN`** (hijau), **`AVOID: NEWS (MANUAL)`** (`manual_news_avd=true`), **`AVOID: S&D (PDH+PDL)`** (PDH & PDL tersapu), **`AVOID: S&D (ASIA H+L)`** (jika `sd_asia_mode="AVOID"`), **`AVOID: ADR >= 100%`** (jika `adr_mode` diubah ke `"AVOID"`), **`AVOID: FRI >= 12:00 NY`** (Jumat mulai jam `12:00 NY`), **`CAUTION: S&D (PDH+PDL)`**, **`CAUTION: S&D (ASIA H+L)`** *(bila range Asia `>= 20%` ADR & dua sisi Asia tersapu)*, **`CAUTION: ADR >= 100%`** *(default NASDAQ saat rentang harian `>= 100%` ADR 14D)*, **`CAUTION: POST-EXP (<X>%)`** (kemarin ekspansi `>= 150%` ADR), **`CAUTION: PREV INSIDE DAY`** (kemarin *inside day*), **`CAUTION: KONFLIK D/4H`** (bias Daily vs 4H berlawanan), **`CAUTION: 1H BEDA ARAH`** (D=4H, tetapi 1H berlawanan). |
| **2** | `Kill Zone` | **`ASIA KZ`** *(hanya jika `en_asia_kz` diaktifkan)*, **`LONDON KZ`** / **`LDN KZ + SB`**, **`NY AM KZ`** / **`NY AM + SB`**, **`LDN CLOSE`** / **`LDN CLS + SB`**, **`NY PM KZ`** / **`NY PM + SB`**, **`LDN SB`**, **`NY AM SB`**, **`NY PM SB`**, **`ICT MACRO`** *(plus sufiks **` + MAC`** bila ICT Macro aktif bersamaan dengan KZ/SB, mis. `NY AM KZ + MAC` saat `09:50` atau `NY AM + SB + MAC` saat `10:50`)*, **`NY LUNCH`**, **`ROLLOVER`**, **`OUTSIDE KZ`**, **`TF > 1H`**, **`TF > 4H`**. |
| **3** | `ADR (14D)` | Format **`<pct>% (<today_rng>/<d_adr>)`** — hijau jika `< 85%` (`adr_avoid_pct - 15%`), kuning saat mendekati atau melampaui `100%` (`adr_mode="CAUTION"`), merah hanya jika `adr_mode` diubah ke `"AVOID"`. |
| **4** | `PO3 (TDO)` | **`BELOW TDO (Disc) ✓`** / **`BELOW TDO (Disc) (vs D)`**, **`ABOVE TDO (Prem) ✓`** / **`ABOVE TDO (Prem) (vs D)`**, **`AT TDO`**, atau **`-`** (TF `> 4H`). |
| **5** | `HTF Bias` | Format **`D:<▲/▼/—> 4H:<▲/▼/—> 1H:<▲/▼/—>`** diikuti **`✓`** (D, 4H, 1H selaras), **`[D≠4H]`**, atau **`[4H≠1H]`**. |
| **6** | `Seek & Dest` | **`CLEAN (0/2)`**, **`1 Sisi Swept (OK)`**, **`Asia Kecil (<20%)`** (2 sisi Asia tersapu tapi range `< 20%` ADR sehingga diabaikan), **`S&D 2 SISI (AVOID)`**, **`S&D 2 SISI (CAUT)`**, **`S&D 2 SISI (OFF)`**. |
| **7** | `ERL Atas` | Level ERL terdekat di atas `close` yang belum tersapu (`<Tag> @ <Harga>`, mencakup `RTH H`, `NY PM H`, `PDH`, `PWH`, `Asia H`, `LDN H`, `NY H`), atau **`All Swept`**. |
| **8** | `ERL Bawah` | Level ERL terdekat di bawah `close` yang belum tersapu (`<Tag> @ <Harga>`, mencakup `RTH L`, `NY PM L`, `PDL`, `PWL`, `Asia L`, `LDN L`, `NY L`), atau **`All Swept`**. |
