# Bagian 1 — Panduan Operasional & Referensi Anotasi (`XAUUSD 01 Compass`)

## 1. Peran Skrip & Cara Pasang di TradingView

- **File Bundle**: `pairs/xauusd/01_compass_xauusd.pine` (`shorttitle="XAU.Comp"`, versi **Compass v3**, `overlay=true`, `5/40` `request.security`).
- **Instrumen Target**: **`FX:XAUUSD`** (Gold Spot, zona waktu **`America/New_York`**).
- **Peran di Chart**: Bertindak sebagai **Slot 1 (Peta Makro & Gatekeeper Harian)**. Script 1 **tidak** menghasilkan sinyal entry/SL/TP — seluruh filter akun Funded (*ADR Exhausted*, *Seek & Destroy*, *NY Lunch*, *Rollover*, *Jumat Sore*) serta peta likuiditas eksternal (*ERL*, *PO3/TDO*, *Kill Zones*) dipusatkan di sini agar chart **Slot 2 (`02_trigger`)** tetap bersih dari gangguan Gatekeeper.
- **Tata Letak Anti-Tabrakan dengan Slot 2**:
  - **Panel `COMPASS v3`**: Posisi default **`Top Right`** (sementara panel `02_trigger` berada di `Bottom Right`).
  - **Label Garis ERL**: Diletakkan pada lane kanan **`48+` bar** (`ext_erl_base = 48`) dengan `auto_stagger = true` (`stagger_step = 7`), sehingga tidak bertumpuk dengan label rencana eksekusi `02_trigger` di lane `6..40`.
- **Langkah Pasang**:
  1. Buka chart **`FX:XAUUSD`** (disarankan `M5` / `M15` untuk eksekusi harian).
  2. Salin isi `pairs/xauusd/01_compass_xauusd.pine` ke **Pine Editor** → klik **Add to chart**.
  3. Klik **Settings → Defaults → Reset settings** setiap kali memperbarui kode agar seluruh default XAUUSD terkunci.

---

## 2. Workflow Cek Harian Sebelum Entry (XAUUSD)

Jalankan urutan 5 langkah berikut tepat sebelum mencari setup di `02_trigger`:

| Urutan | Fokus Pengecekan | Baca di Panel / Chart | Aturan Keputusan Khusus XAUUSD |
| :---: | :--- | :--- | :--- |
| **1** | **Gatekeeper Harian** | Baris `COMPASS v3`, `Daily Filter`, `Seek & Dest`, `ADR (14D)` | **STOP entri baru** jika `AVOID TODAY` (`ADR >= 85%`, `S&D PDH+PDL`, `Fri >= 11:00 NY`, atau `NEWS MANUAL`), `AVOID (NY LUNCH)` (`12:00–13:30 NY`), atau `AVOID (ROLLOVER)` (`16:00–18:00 NY`). Jika `CAUTION` (`S&D Asia` dgn range `>= 15% ADR`, `POST-EXP >= 150%`, `PREV INSIDE DAY`, `KONFLIK D/4H`, `1H BEDA ARAH`), turunkan ukuran risiko atau tunggu konfirmasi paling ketat. |
| **2** | **PO3 & TDO (`00:00 NY`)** | Baris `PO3 (TDO)` & garis `TDO` | Cek posisi harga terhadap **True Day Open (`00:00 NY`)**. Setup `BUY` ideal di **`BELOW TDO (Disc)`** dan `SELL` ideal di **`ABOVE TDO (Prem)`** (*Power of 3* akumulasi/manipulasi sebelum ekspansi). Jika `✓`, posisi TDO sejalan dengan bias Daily. |
| **3** | **HTF Bias (`D / 4H / 1H`)** | Baris `HTF Bias` | Pastikan minimal `4H` dan `1H` searah (`D` ikut mendukung lebih baik). Tag `[D≠4H]` atau `[4H≠1H]` memberi peringatan transisi tren. |
| **4** | **Peta ERL Terdekat** | Baris `ERL Atas` / `ERL Bawah` & garis chart | Identifikasi kolam likuiditas terdekat yang belum tersapu (`PDH/PDL`, `PWH/PWL`, `Asia H/L`, `LDN H/L`, `NY H/L`) sebagai kandidat *sweep* awal atau target `DOL` bagi `02_trigger`. |
| **5** | **Kill Zone & Open Anchor** | Baris `Kill Zone` & shading/label sesi | Fokus pada sesi aktif XAUUSD: **Asia (`20:00–00:00 NY`)**, **London (`02:00–05:00 NY`)**, **NY AM (`07:00–10:00 NY` — termasuk `08:20 O` COMEX Gold & `08:30 O` Macro)**, serta **London Close (`10:00–12:00 NY`)**. `NY PM` dan `ICT Macros` **OFF** secara default untuk XAUUSD. |

---

## 3. Daftar Lengkap Anotasi Chart (`01_compass_xauusd.pine`)

| Anotasi / Elemen Chart | Status Default XAUUSD | Gaya & Warna Default | Kondisi Muncul & Arti Operasional |
| :--- | :---: | :--- | :--- |
| `TDO` | **ON** (`show_tdo=true`) | Garis *Dashed* 1px (`#b2b5be`) | **True Day Open (`00:00 NY`)**; pembatas zona *Discount* (bawah `TDO`) dan *Premium* (atas `TDO`) pada TF intraday. |
| `08:20 O` | **ON** (`show_open_0820=true`) | Garis *Dotted* 1px (`#ffd54f`) | **COMEX Gold Open (`08:20 NY`)**; level acuan manipulasi *judas swing* sesi emas New York (tampil di TF `<= 10m`). |
| `08:30 O` | **ON** (`show_open_0830=true`) | Garis *Dotted* 1px (`#ffd54f`) | **US Macro / News Open (`08:30 NY`)**; jangkar pembukaan rilis data makro AS (tampil di TF `<= 30m`). |
| `09:30 O` | **OFF** (`show_open_0930=false`) | Garis *Dashed* 1px (`#ffd54f`) | **Equity Cash Open (`09:30 NY`)**; dimatikan default di XAUUSD karena fokus emas berada pada `08:20` & `08:30 NY`. |
| `NWOG` / `NDOG` | **OFF** (`show_nwog_ndog=false`) | Garis *Dotted* 1px (`#9575cd`) | **New Week Opening Gap** & **New Day Opening Gap**; dimatikan default agar chart XAUUSD tetap bersih, dapat diaktifkan di Group 3. |
| `PWH` / `PWL` | **ON** (`show_pw=true`) | Garis *Solid* 1px (`#ab47bc`) | **Previous Week High / Low**; batas likuiditas mingguan eksternal utama. |
| `PDH` / `PDL` | **ON** (`show_pd=true`) | Garis *Solid* 1px (`#2962ff`) | **Previous Day High / Low**; jika keduanya tersapu di hari yang sama, Gatekeeper memicu `AVOID: S&D (PDH+PDL)`. |
| `Asia H` / `Asia L` | **ON** (`show_asia_hl=true`) | Garis *Dashed* 1px (`#26c6da`) | High/Low sesi Asia (`20:00–00:00 NY`); digambar setelah sesi Asia tutup (`00:00 NY`). |
| `LDN H` / `LDN L` | **ON** (`show_ldn_hl=true`) | Garis *Dashed* 1px (`#42a5f5`) | High/Low sesi London (`02:00–05:00 NY`); digambar setelah sesi London tutup. |
| `NY H` / `NY L` | **ON** (`show_ny_hl=true`) | Garis *Dashed* 1px (`#ff9800`) | High/Low sesi NY AM (`07:00–10:00 NY`); digambar setelah sesi NY AM selesai. |
| `NY PM H` / `NY PM L` | **OFF** (`show_nypm_hl=false`) | Garis *Dashed* 1px (`#ab47bc`) | High/Low sesi NY PM (`13:30–16:00 NY`); nonaktif default pada XAUUSD. |
| `RTH H` / `RTH L` | **OFF** (`show_prev_rth=false`) | Garis *Solid* 1px (`#66bb6a`) | High/Low sesi reguler ekuitas AS hari sebelumnya (`09:30–16:00 NY`); khusus indeks, nonaktif default pada XAUUSD. |
| `x <ERL>` *(mis. `x PDH`, `x Asia L`)* | Muncul jika `active_only=false` | Garis *Dotted* redup (`#787b86`) | Level ERL yang **sudah tersapu** harga hari ini. Saat `active_only=true` (default), garis ERL tersapu otomatis dihapus dari chart. |
| Shading & Label `ASIA KZ`, `LDN KZ`, `NY AM`, `LDN CLS`, `NY PM` | `ASIA KZ`, `LDN KZ`, `NY AM`, `LDN CLS` **ON**; `NY PM` **OFF** | Shading transparan (`93%`) + label di atas bar pembuka sesi (`show_kz_bg`, `show_kz_lbl`) | Menandai jendela waktu Kill Zone aktif: `ASIA KZ` (`#26c6da`), `LDN KZ` (`#42a5f5`), `NY AM` (`#ff9800`), `LDN CLS` (`#ec407a`), `NY PM` (`#ab47bc`). |
| Shading `Silver Bullet` & `ICT Macro` | `LDN SB` & `NY AM SB` **ON** (`sb_scope="Ikuti KZ Aktif"`); `NY PM SB` & `Macro` **OFF** | Shading kuning `#ffb300` (`91%`) untuk SB; cyan `#00bcd4` (`91%`) untuk Macro | Jendela algoritma **Silver Bullet** (`03:00–04:00` & `10:00–11:00 NY` aktif karena `LDN` & `LDNC` aktif; `14:00–15:00 NY` nonaktif karena `NY PM` OFF). Status SB/Macro ditampilkan lewat kolom `Kill Zone` panel. |
| Zona `NY LUNCH` & `ROLLOVER` | Selalu dipantau (`12:00–13:30` & `16:00–18:00 NY`) | Shading redup abu `#787b86` (`95%`) + status merah panel | Menandai jendela likuiditas tipis/spread melebar (`AVOID (NY LUNCH)` dan `AVOID (ROLLOVER)`). |

---

## 4. Referensi Lengkap 9 Baris Panel `COMPASS v3`

Panel `COMPASS v3` (`2 × 9` sel, posisi default **`Top Right`**) merangkum status izin trading hari ini dan kondisi makro real-time.

| Baris | Label Kiri | Seluruh Variasi Nilai Kolom Kanan & Kondisi Pemicu |
| :---: | :--- | :--- |
| **0** | `COMPASS v3` | **`TRADE OK`** (hijau: di dalam KZ aktif, tanpa `AVOID`/`CAUTION`), **`TRADE (CAUTION)`** (kuning: di dalam KZ aktif, ada peringatan `CAUTION`), **`AVOID TODAY`** (merah: Gatekeeper harian memblokir trading), **`AVOID (NY LUNCH)`** (merah: pukul `12:00–13:30 NY`), **`AVOID (ROLLOVER)`** (merah: pukul `16:00–18:00 NY`), **`HTF VIEW`** / **`HTF (CAUTION)`** (tampil saat chart di TF `> 1H`), **`WAIT KZ`** (abu: di luar Kill Zone aktif pada TF `<= 1H`). |
| **1** | `Daily Filter` | **`CLEAN`** (hijau, lolos semua filter), **`AVOID: NEWS (MANUAL)`** (`manual_news_avd=true`), **`AVOID: S&D (PDH+PDL)`** (PDH & PDL tersapu), **`AVOID: S&D (ASIA H+L)`** (jika `sd_asia_mode="AVOID"`), **`AVOID: ADR >= 85%`** (rentang hari ini mencapai `>= 85%` ADR 14D), **`AVOID: FRI >= 11:00 NY`** (Jumat mulai jam `11:00 NY`), **`CAUTION: S&D (PDH+PDL)`**, **`CAUTION: S&D (ASIA H+L)`** *(default XAUUSD bila range Asia `>= 15%` ADR & dua sisinya tersapu)*, **`CAUTION: ADR >= 85%`**, **`CAUTION: POST-EXP (<X>%)`** (kemarin ekspansi `>= 150%` ADR), **`CAUTION: PREV INSIDE DAY`** (high/low kemarin di dalam hari sebelumnya), **`CAUTION: KONFLIK D/4H`** (bias Daily vs 4H berlawanan), **`CAUTION: 1H BEDA ARAH`** (D=4H, tetapi 1H berlawanan). |
| **2** | `Kill Zone` | **`ASIA KZ`**, **`LONDON KZ`** / **`LDN KZ + SB`**, **`NY AM KZ`** / **`NY AM + SB`**, **`LDN CLOSE`** / **`LDN CLS + SB`**, **`NY PM KZ`** / **`NY PM + SB`**, **`LDN SB`**, **`NY AM SB`**, **`NY PM SB`**, **`ICT MACRO`** *(plus sufiks **` + MAC`** bila ICT Macro kebetulan beririsan dengan KZ/SB)*, **`NY LUNCH`**, **`ROLLOVER`**, **`OUTSIDE KZ`**, **`TF > 1H`**, **`TF > 4H`**. |
| **3** | `ADR (14D)` | Format **`<pct>% (<today_rng>/<d_adr>)`** — hijau jika `< 70%` (`adr_avoid_pct - 15%`), kuning saat mendekati ambang `85%`, merah saat mencapai `>= 85%` dan `adr_mode = "AVOID"`. |
| **4** | `PO3 (TDO)` | **`BELOW TDO (Disc) ✓`** (harga di bawah TDO dan Daily bias Bullish) / **`BELOW TDO (Disc) (vs D)`** (Daily Bearish), **`ABOVE TDO (Prem) ✓`** (harga di atas TDO dan Daily bias Bearish) / **`ABOVE TDO (Prem) (vs D)`** (Daily Bullish), **`AT TDO`**, atau **`-`** (pada TF `> 4H`). |
| **5** | `HTF Bias` | Format **`D:<▲/▼/—> 4H:<▲/▼/—> 1H:<▲/▼/—>`** diikuti tag **`✓`** (D, 4H, 1H selaras), **`[D≠4H]`** (konflik Daily vs 4H), atau **`[4H≠1H]`** (Daily=4H tetapi 1H berbeda). |
| **6** | `Seek & Dest` | **`CLEAN (0/2)`** (belum ada sisi PDH/PDL/Asia tersapu), **`1 Sisi Swept (OK)`** (baru 1 sisi tersapu — sehat untuk model 1-arah), **`Asia Kecil (<15%)`** (2 sisi Asia tersapu tapi range Asia `< 15%` ADR sehingga diabaikan), **`S&D 2 SISI (AVOID)`**, **`S&D 2 SISI (CAUT)`**, **`S&D 2 SISI (OFF)`**. |
| **7** | `ERL Atas` | Level ERL terdekat di atas `close` yang belum tersapu (`<Tag> @ <Harga>`, mis. `PDH @ ...` / `LDN H @ ...`), atau **`All Swept`** jika seluruh ERL atas aktif sudah tersapu. |
| **8** | `ERL Bawah` | Level ERL terdekat di bawah `close` yang belum tersapu (`<Tag> @ <Harga>`, mis. `PDL @ ...` / `Asia L @ ...`), atau **`All Swept`**. |
