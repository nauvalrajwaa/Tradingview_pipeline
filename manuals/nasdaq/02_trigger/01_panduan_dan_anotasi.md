# Bagian 1 — Panduan Operasional & Referensi Anotasi (`NASDAQ 02 Trigger`)

## 1. Peran Skrip & Cara Pasang Wajib di TradingView

- **File Bundle (`indicators/`)**:
  - **Single-TF (`v6.5`)**: `pairs/nasdaq/indicators/01_trigger_single_nasdaq.pine` (`shorttitle="NQ.Trig"`, `150` input, `overlay=false` + `force_overlay=true`).
  - **MTF (`v1.0`)**: `pairs/nasdaq/indicators/02_trigger_mtf_nasdaq.pine` (`shorttitle="NQ.MTF.I"`, `150` input, `overlay=false` + `force_overlay=true`).
- **Arsitektur Bersih Live Execution**: Kedua indikator **bebas dari Gatekeeper** (filter Gatekeeper berada di `01_compass_nasdaq.pine`) dan **bebas dari position sizing**. Mode `overlay=false` merender *sub-pane* **Quarterly Theory** di bawah chart, sementara `force_overlay=true` menggambar seluruh anotasi struktur, likuiditas, **GxT Triad SMT**, `PQ H/L`, dan rencana entry langsung di chart **`OANDA:NAS100USD`**.
- **Kalibrasi Inti NASDAQ**:
  - **GxT Triad SMT (3 Aset CFD Real-Time)**: `OANDA:NAS100USD` (Chart) + `OANDA:SPX500USD` (`Comp1`, `inv_comp1=false`) + `OANDA:US30USD` (`Comp2`, `inv_comp2=false`) — mengaktifkan penuh **`SMT BRK` (2-vs-1)**, **`PROX`**, dan **`SS ✓`** lintas 3 indeks utama AS.
  - **Smooth ATR Anti-09:30 NY**: `use_smooth_atr = true` (`max(ATR14, 0.8×ATR50)`), `disp_atr_mult = 0.7`, `run_atr_max = 1.35`.
  - **SL ATR Fraction**: `sl_buf_mode = "ATR Fraction"` (`0.12`), `min_sl_atr = 0.6` (`min_sl_action = "Perluas SL ke Min ATR"`), `min_sl_pct = 0.0%`.
  - **Buffer Entry `tCISD/iFVG`**: `conf_ent_buf_mode = "Off"`, `conf_ent_buf_val = 0.0`.
  - **Sesi & ERL Indeks**: `LDN KZ` (`0200-0500`), `NY AM` (`0830-1100`), **`NY PM ON`** (`1330-1600`), **`Macros ON`**, **`use_prev_rth_erl = true`** (`RTH H/L 09:30-16:00 NY` dilacak sebagai pemicu sweep & target DOL); `Asia KZ` & `LDNC` **OFF**.

### Prosedur Pasang Wajib (Jangan Dilewati!)
1. **Wajib Remove & Re-Add untuk Sub-Pane QT Bawah**: Jika di chart sebelumnya terpasang versi `overlay=true`, **hapus (Remove)** indikator lama terlebih dahulu lalu **Add to chart** ulang agar *sub-pane* `Weekly / Daily 6H / 90m / Micro` muncul di bawah chart utama.
2. **Wajib Reset Settings Setelah Update**: Setiap kali mengganti kode di Pine Editor, klik **Settings → Defaults → Reset settings** agar enum TradingView tidak bergeser (`bias_align_mode = "4H + 1H Aligned"`, `smt_mode = "Triad (GxT: 3 Aset)"`, `min_sl_action = "Perluas SL ke Min ATR"`).
3. **Pastikan 1 Broker Konsisten (`OANDA`)**: Chart `OANDA:NAS100USD`, `Comp1` `OANDA:SPX500USD`, dan `Comp2` `OANDA:US30USD` memiliki jam *rollover* dan *quote* seragam untuk akurasi Triad SMT.

---

## 2. Perbandingan Singkat: Single-TF (`01_trigger_single`) vs MTF (`02_trigger_mtf`)

| Aspek | `01_trigger_single_nasdaq.pine` (`v6.5`) | `02_trigger_mtf_nasdaq.pine` (`v1.0`) |
| :--- | :--- | :--- |
| **Timeframe Mesin Eksekusi** | 1 mesin pada **TF chart aktif** (`<= max_ltf_in`, default `M30`). | **Multi-TF paralel**: prioritas **`M15 > M5 > M3`** + *fallback* sapuan `M5/M3/M1` via `request.security_lower_tf("1")`. |
| **Penempatan Terbaik** | Chart **`M5`** atau **`M15`** untuk fokus satu struktur bersih. | Chart **`M5`** (`M15 > M5` aktif + `TS (M1)` identik dengan chart `M1`). |
| **HTF Auto-Upgrade** | Tidak ada (`WAIT RETEST` hanya diganti jika setup baru di TF sama, kecuali terlindungi guard `⚡EARLY` atau `protect_active`). | Aktif (`en_htf_auto_upgrade=true`): limit `M3`/`M5` dibekukan (`UPG→M15`) jika `M15` searah terkonfirmasi. |
| **SMT Replay Feed** | Mengikuti TF chart (`Chart TF`). | Tersedia `smt_feed_tf` (`Chart TF`, `15m`, `30m`, `60m`) untuk menjaga 3-aset Triad SMT tetap hidup jauh ke belakang. |
| **Panel Checklist** | `TRIGGER v6.5` (`2 × 13` baris). | `MTF TRIG v1.0` (`2 × 13` baris, tambah `MTF Engine` & `Quarter (SSMT)`). |

---

## 3. Mekanisme Entri 2 Jalur Lengkap & Kontrol Bar (`min_annot_bars` vs `max_bars_hist`)

### 3.1 Perbandingan Jalur 1 (`Protokol Baku MSS Lintas TF`) vs Jalur 2 (`⚡EARLY V-Shape Sebelum MSS`)

Kedua indikator memiliki **2 jalur resmi** untuk melahirkan *Order Plan* (`ENTRY`, `SL`, `TP1`, `TP2`). Perbedaan intinya berada di tahap konfirmasi *shift* dan cara memilih harga *limit*:

| Tahap Alur | Jalur 1: Protokol Baku (`MSS Lintas TF`) | Jalur 2: `⚡EARLY` (Pola *V-Shape* Sebelum `MSS`) |
| :--- | :--- | :--- |
| **Tahap 1 — Pemicu Awal (Liquidity / POI)** | Sapuan `ERL` (termasuk `RTH H/L` & `NY PM H/L`), `Sesi`, atau `Int` (pada MTF dapat datang dari `M15/M5/M3/M1`) **ATAU** `IRL Tap` (`enable_irl_tap=true`). Wajib sudah *reclaim* + *displacement* (atau `TS`/`TS-2B`). | **Lebih ketat**: jika `early_req_poi=true` (default), wajib didahului **POI HTF** (`IRL Tap` atau `Sweep ERL` termasuk `RTH H/L` dalam jendela `max_wait_mss + 2` bar) — sapuan `Int` saja tanpa `ERL`/`IRL` ditolak. Jika `early_req_kz=true` (default), wajib berada di dalam **Kill Zone / SB / Macro aktif** (`KZ✓`). |
| **Tahap 2 — Konfirmasi *Shift* (*Trigger*)** | **`MSS` terkonfirmasi** (*close* menembus swing pivot LTF `3` kiri / `2` kanan dalam `<= 18` bar, plus *displacement* jika `req_mss_disp=true`). Di MTF berjenjang **`M15 > M5 > M3`** termasuk lintas TF (mis. sweep `M1`/`M3` memicu `MSS M5`/`M15`). | **Belum `MSS`**, tetapi `tCISD` **dan** `iFVG` tembus bersamaan + ada *displacement* (`early_mode = "iFVG + tCISD (Ketat)"`). Dirancang menangkap pembalikan **V-Shape** (impuls tajam open `09:30 NY` / *Macro* tanpa swing antara sehingga `MSS` baru tembus jauh di atas/bawah). Garis `MSS` asli tetap tergambar *on-track* saat nanti tersentuh. |
| **Tahap 3 — Filter Kualitas Wajib (Keduanya)** | **1)** Searah `Filter Arah` (`Auto 4H+1H` / `Manual` / `Both`);<br>**2)** Lolos **`Minimal Rank`** (default `A = 4/5` dari 5 pilar; `IRL Tap` dibatasi maks `A`);<br>**3)** Lolos jarak SL (`min_sl_atr = 0.6×Smooth ATR` di NASDAQ → otomatis `Perluas SL ke Min ATR`, dan `max_sl_atr = 3.5`);<br>**4)** Lolos `min_rr >= 2.0` (`rr_basis = TP2`) & `dol_obs_mode` (`Warn Only` default);<br>**5)** Lolos **`protect_active = true`** (tidak menimpa trade yang sedang berjalan). | **Sama persis 100%** dengan Jalur 1 (`Filter Arah`, `Minimal Rank >= A`, `min_sl_atr = 0.6` perluas otomatis, `max_sl_atr`, `min_rr >= 2.0`, `dol_obs_mode`, serta proteksi `protect_active = true`). Pada `Single`, `WAIT RETEST` milik `⚡EARLY` juga tidak ditimpa oleh `MSS` susulan searah selama belum *fill*. |
| **Tahap 4 — Penentuan Titik Limit Entry** | Mengikuti **`entry_prio`** (default NASDAQ: **`FVG Dulu (ICT 2022)`** → cek `FVG50` lalu `tCISD` → `iFVG` → `MSS` → `EQ`). Di NASDAQ `conf_ent_buf = Off (0.0)` secara default (murni tanpa geseran). | Otomatis memilih level **`iFVG` atau `tCISD` yang paling dekat ke `close`** saat bar konfirmasi (agar peluang *fill* pada *pullback* dangkal V-Shape indeks tetap tinggi), ditambah `conf_ent_buf` jika pengguna mengaktifkannya. |

### 3.2 Penjelasan Teknis: 2 `MSS` Searah Beruntun & Proteksi `protect_active`

- **Kenapa Bisa Muncul 2 Garis `MSS` Searah Beruntun Tanpa `MSS` Lawan di Tengahnya?**
  Di dalam mesin skrip, setiap kali terjadi **sapuan likuiditas baru (`SweepEvent`)** (atau `IRL Tap` baru) saat arah bias masih sama, mesin membuka `PendingSetup` baru dan mencari pivot swing terdekat yang valid setelah sapuan tersebut. Ketika *close* menembus pivot swing baru itu, skrip menggambar anotasi *on-track* `MSS (<TF>)` untuk menandai bahwa *PendingSetup* kedua tersebut telah terkonfirmasi. Secara teori SMC klasik, penembusan kedua yang searah dengan `MSS` pertama sebenarnya adalah **BOS (*Break of Structure* / *continuation*)**, namun di chart tetap diberi label seragam `MSS (<TF>)` agar konsisten dengan arsitektur mesin pemicu berbasis sweep.
- **Cara Kerja Proteksi `protect_active = true` (Anti-Timpa Trade Aktif)**:
  Selama masih ada posisi aktif berstatus **`ACTIVE (MKT)`**, **`FILLED ✓`**, **`BE (1:1 R)`**, **`TP1 HIT (BE)`**, atau **`TP1 HIT (HOLD)`** — baik berasal dari jalur `⚡EARLY` maupun `MSS` — fungsi `is_protected()` mengunci *ActivePlan*:
  - Seluruh struktur baru di chart (`TS`, `TS-2B`, `Swp+Disp`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`) **tetap digambar *on-track*** ke *ring-buffer* FIFO sehingga jejak *order-flow* indeks tetap utuh.
  - Namun setup baru tersebut **tidak menimpa panel kanan bawah maupun garis Order Plan aktif** sampai trade lama selesai (`HIT TP2 ✓`, `HIT BE ✓`, `HIT SL ✗`).
  - Jika Anda ingin panel kanan bawah selalu menampilkan setup terbaru meskipun trade lama masih berjalan, ubah `protect_active = false` di Group `5. Proteksi Plan Aktif, Pembersihan & Lifecycle`.

### 3.3 Anotasi Tempat Entri, 8 Sumber Harga Entri & Logika Penempatannya

#### Sub-Tabel A — Anatomi Lengkap Anotasi Garis Entry (`◄ ENTRY`, `IN ✓`, `ENT ...`)

| Contoh Label Aktual di Chart NASDAQ | Posisi & Waktu Muncul | Arti Setiap Komponen Label |
| :--- | :--- | :--- |
| `◄ ENTRY [M15] (tCISD) 21450.25 • WAIT` | Ujung kanan garis solid hijau-teal (`#00838f`) saat plan aktif menunggu *retest*. | `◄ ENTRY`: garis harga limit; `[M15]`: TF konfirmasi `MSS` (`M15`/`M5`/`M3`); `(tCISD)`: sumber PD Array tempat entri; `21450.25`: harga limit akhir; `• WAIT`: status belum tersentuh harga. |
| `◄ ENTRY ⚡EARLY [M5] (iFVG) 21385.50 • IN ✓` | Diperbarui seketika saat candle berikutnya menyentuh garis limit. | `⚡EARLY`: berasal dari Jalur 2 sebelum `MSS`; `[M5]`: TF mesin; `(iFVG)`: batas inversi FVG terdekat ke `close`; `• IN ✓`: order limit sudah resmi terisi (*filled*). |
| `IN ✓ [M15]` *(atau `IN ✓ ⚡EARLY [M5]`)* | Pin label tepat di koordinat `(time, plan.entry)` pada candle *fill*. | Penanda visual abadi di *bar* tempat limit order tersentuh sehingga audit *fill* historis bisa dicek langsung di titik koordinat harga. |
| `ENT [M3] (tCISD) • UPG→M15` | Label garis entry yang dibekukan saat `keep_hist=true`. | Plan limit `M3` belum sempat *fill* lalu digantikan konfirmasi `MSS M15` searah (**HTF Auto-Upgrade**). |
| `ENT [M15] (tCISD) • IN ✓ → HIT TP2 ✓` | Label garis entry historis setelah trade selesai (`TP2` / `BE` / `SL` / `MISSED` / `EXPIRED`). | Merangkum riwayat penuh di garis entry tanpa perlu label akhir terpisah untuk status non-level (`MISSED`, `EXPIRED`, `NO FILL`, `INVALID`). |

> **Aturan Anti-Lookahead pada Wick Candle Pemicu (`bar_index > plan.bar`)**: Garis `ENTRY` baru terbit pada harga *close* candle konfirmasi `MSS` atau `⚡EARLY` (`plan.bar`). Oleh karena itu, *wick* candle pemicu itu sendiri **tidak pernah dihitung menjemput order** — pengecekan jemputan (`IN ✓`) maupun kena `SL`/`TP1` baru aktif mulai candle berikutnya (`bar_index > plan.bar` dan `barstate.isconfirmed` pada MTF).
>
> **Cara Kerja `Buffer Entry tCISD/iFVG` (`conf_ent_buf`) di NASDAQ**: Secara default NASDAQ memakai `conf_ent_buf_mode = "Off"`, `conf_ent_buf_val = 0.0` (limit murni di level `tCISD` atau `iFVG` tanpa geseran). Jika diaktifkan (`Points`, `Ticks`, atau `ATR Fraction`), skrip otomatis menaikkan limit BUY (`+buf`) atau menurunkan limit SELL (`-buf`) dan melakukan *clamp* aman (`<= close - syminfo.mintick` untuk BUY; `>= close + syminfo.mintick` untuk SELL) agar limit tidak pernah melampaui `close` candle pemicu.

#### Sub-Tabel B — 8 Sumber Harga Tempat Entri (`FVG50`, `FVG`, `tCISD`, `iFVG`, `OTE`, `MSS`, `EQ`, `MKT`)

| Tag di Label `ENTRY` | Kepanjangan & Rumus Harga di Kode | Kondisi Syarat Validnya | Kenapa Dijadikan Tempat Entri (Logika ICT) & Prioritasnya |
| :--- | :--- | :--- | :--- |
| `FVG50` | **Fair Value Gap 50% (*Consequent Encroachment*)**<br>`(fvg_top + fvg_bot) / 2` | Ada FVG *displacement* aktif (`disp_fvg_top/bot` belum ter-mitigasi penuh oleh harga) dan titik tengahnya berada ketat di antara `close` dan `SL`. | Institusi paling sering menyeimbangkan 50% ketidakseimbangan impuls (*CE*) sebelum melanjutkan ekspansi; **Prioritas #1** pada `entry_prio = "FVG Dulu (ICT 2022)"` (default NASDAQ) dengan `fvg_entry_lvl = "50% CE"`. |
| `FVG` | **Fair Value Gap Outer Edge**<br>BUY: `fvg_top` \| SELL: `fvg_bot` | `fvg_entry_lvl = "Outer Edge"`, ada FVG *displacement* aktif, dan tepi luarnya berada di antara `close` dan `SL`. | Opsi lebih agresif saat momentum pembukaan NY (`09:30`) sangat kencang agar order tersentuh di tepi FVG tanpa menunggu retrace hingga 50%. |
| `tCISD` | **True Change in State of Delivery**<br>`pend.cisd_open` (`open` candle pertama rangkaian candle lawan) ± `conf_ent_buf` (`0.0` default NASDAQ) | Rangkaian candle lawan (*down-run* untuk BUY / *up-run* untuk SELL) sudah ditembus *close*, dan levelnya berada di antara `close` dan `SL`. | Titik perubahan kendali *order-flow* institusi (*Order Block / State of Delivery flip*) yang sering menjadi pijakan *mitigation* pertama; **Prioritas #1** di mode `tCISD / iFVG Dulu` & `tCISD / iFVG Saja`, serta kandidat terdekat di `⚡EARLY`. |
| `iFVG` | **Inversion Fair Value Gap**<br>BUY: `act_bear_fvg_top` \| SELL: `act_bull_fvg_bot` ± `conf_ent_buf` (`0.0` default NASDAQ) | Ada FVG lawan (`<= 12` bar) yang baru ditembus *close* (`ifvg_hit=true`), dan garis batas inversinya berada di antara `close` dan `SL`. | Bekas zona *supply/demand* lawan yang gagal menahan harga lalu berbalik menjadi *support/resistance* (*polarity flip*); sangat efektif pada pembalikan V-Shape & menjadi kandidat utama di `⚡EARLY`. |
| `OTE` | **Optimal Trade Entry (`0.65` Retracement)**<br>`sl_p + (close - sl_p) × 0.35` *(65% turun dari `close` menuju `SL`)* | `fvg_entry_lvl = "OTE (0.65)"` dan nilai `ote` berada di antara `close` dan `SL`. | Zona *deep discount/premium* klasik ICT (rentang Fibonacci `0.62–0.705`) untuk memaksimalkan `R:R` dan memperketat jarak ke `SL` tanpa bergantung pada keberadaan FVG. |
| `MSS` | **Market Structure Shift Pivot Level**<br>`pend.mss_lvl` (atau `close` jika `early_ok`) | Seluruh kandidat prioritas di atasnya (`FVG`/`tCISD`/`iFVG`) tidak tersedia atau berada di luar rentang `close..SL`, sedangkan `mss_lvl` berada di dalam rentang `close..SL`. | Berfungsi sebagai *Breaker / S-R Flip* pada struktur yang baru ditembus; menjadi *fallback* struktural sebelum jatuh ke `EQ`. |
| `EQ` | **Equilibrium (`50%` Range `close..SL`)**<br>`(close + sl_p) / 2` | `entry_prio != "tCISD / iFVG Saja"` dan seluruh kandidat sebelumnya (`FVG`, `tCISD`, `iFVG`, `MSS`) tidak memenuhi rentang `close..SL`. | *Fallback* terakhir yang menjamin limit order selalu berada di separuh *discount* (untuk BUY) atau *premium* (untuk SELL) daripada mengejar harga di `close`. |
| `MKT` | **Market Order (`Close` Konfirmasi)**<br>`close` candle pemicu | `entry_type = "Market (Close MSS)"` dipilih oleh pengguna. | Masuk instan pada penutupan candle konfirmasi `MSS`/`⚡EARLY` untuk situasi *breakaway* ketika trader tidak ingin mengambil risiko ketinggalan *retest*. |

#### Sub-Tabel C — Anotasi `SL`, `BE`, `TP1`, `TP2` & Alasan Penempatannya

| Level Plan | Rumus & Kalibrasi NASDAQ | Alasan Penempatan (Logika ICT & Risk Control) |
| :--- | :--- | :--- |
| **`SL` (*Stop Loss*)** | Ekstrem sapuan (`pend.sl_raw`) ± `0.12×Smooth ATR` (`sl_buf_mode = "ATR Fraction"`), jika `< 0.6×Smooth ATR` otomatis diperluas ke **`0.6×Smooth ATR`** (`min_sl_action = "Perluas SL ke Min ATR"`), batas atas `max_sl_atr = 3.5`, `min_sl_pct = 0.0%`. | Jika ekstrem *wick* manipulasi ditembus, hipotesis *sweep* batal. Lantai `0.6×Smooth ATR` (`max(ATR14, 0.8×ATR50)`) memberi napas terhadap *stop-run* cepat khas indeks AS tanpa membuang setup valid. |
| **`BE` (*Break-Even*)** | `entry ± 0.02×Smooth ATR` (`be_offset_atr = 0.02`), aktif setelah `TP1` tercapai **dan** *close* candle aman melewati `BE` (`be_safe`). | Menggeser risiko menjadi nol (plus bantalan `0.02×Smooth ATR` untuk menutup biaya *spread* NAS100) setelah target konservatif `TP1` diamankan (`50%` partial). |
| **`TP1` & `TP2` (*Take Profit*)** | Kombinasi **`DOL` lawan** (ERL/RTH/HTF IRL terdekat yang jaraknya `>= max(1.2×SL, 0.3×Smooth ATR)`) + proyeksi **`StdDev`** (`-2.0 / -2.5 SD` dari rentang `ref_lvl..sl_raw`), dibatasi plafon **`max_tp1_rr = 3.0R`**, **`max_tp2_rr = 4.0R`**, dan opsional `cap_tp_adr`. | `TP1` menargetkan *draw* likuiditas terdekat / `-2.0 SD` sebelum *pullback*, sedangkan `TP2` mengejar ekspansi penuh hingga `-2.5 SD` atau `DOL` lanjutan tanpa melampaui kapasitas rentang harian indeks (`3R`/`4R`). |

### 3.4 Kontrol Bar (`min_annot_bars` vs `max_bars_hist`)
- **`min_annot_bars` (`in_annot_win`, default `500` bar)**: Mengontrol jendela **anotasi *on-track* permanen** (`TS`, `TS-2B`, `Swp+Disp`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`, plus kotak sub-pane QT dan garis `PQ H/L`). Setiap struktur valid di dalam `500` bar terakhir langsung tersimpan ke *ring-buffer* FIFO tanpa terhalang *Rank*, *R:R*, *AVOID*, atau posisi aktif (`protect_active`).
- **`max_bars_hist` (`in_window`, default `1500` bar, `0` = semua bar)**: Mengontrol jendela kalkulasi **mesin eksekusi trade, garis Triad SMT, label sinyal (`S/A/B/C`), dan gambar Order Plan (`ENTRY/SL/TP1/TP2`)**. Formula internal `eff_hist = max_bars_hist == 0 ? 0 : math.max(max_bars_hist, min_annot_bars)` memastikan bila `max_bars_hist > 0`, jendela kalkulasi tidak pernah lebih pendek daripada `min_annot_bars`.

---

## 4. Referensi Lengkap Anotasi Chart (`02_trigger`)

### 4.1 Likuiditas, Sweep, HTF IRL & HTF iFVG

| Tag / Anotasi | Skrip | Gaya Garis & Warna Default | Kepanjangan, Kondisi Kemunculan Persis & Perannya dalam Setup |
| :--- | :---: | :--- | :--- |
| `Int SSL` / `Int BSL` | Single & MTF | Garis *Dotted* 1px (`#e65100`; atau `#c67c00` jika `[CB]`) | **(a)** *Internal Sell-Side / Buy-Side Liquidity*. **(b)** Muncul dari *pivot swing* internal (`sw_len = 5` kiri/kanan) yang belum tersapu, maksimal `2` garis aktif per sisi. **(c)** Menjadi kolam likuiditas lokal pemicu sapuan *intraday* di sela sesi NY AM / NY PM. |
| `ERL Sw H` / `ERL Sw L` | Single & MTF | Garis *Dashed* 1px (`#1e5fd6`) | **(a)** *External Range Liquidity Swing High / Low*. **(b)** Muncul dari *major pivot swing* (`> sw_len`) yang masih utuh (*unswept*). **(c)** Menjadi level pemicu sweep berprioritas tinggi (`sw_src = "ERL"`, termasuk syarat POI `⚡EARLY`) sekaligus kandidat target `DOL`. |
| `RTH H/L`, `NY PM H/L`, `LDN/NY H/L`, `PDH/PDL`, `PWH/PWL` | Single & MTF | Dilacak internal oleh mesin sweep & DOL | **(a)** *Regular Trading Hours H/L*, *NY PM H/L*, *Session H/L*, *Previous Day H/L*, *Previous Week H/L*. **(b)** Terbentuk saat sesi/hari/pekan terkait ditutup (`use_prev_rth_erl=true` & `en_nypm_kz=true` di NASDAQ). **(c)** Menjadi pemicu sweep utama indeks AS saat pembukaan *cash open* `09:30 NY` & target `DOL` institusional. |
| `TS` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS (<sumber>)` | **(a)** *Turtle Soup 1-Bar*. **(b)** Muncul saat *wick* menembus level likuiditas lalu *close* langsung kembali ke dalam level pada bar yang sama (`req_disp_on_ts = false`). **(c)** Pemicu sapuan cepat (Pilar 1) yang langsung membuka `PendingSetup` untuk menunggu `MSS` atau `⚡EARLY`. |
| `TS+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS+Disp (<sumber>)` | **(a)** *Turtle Soup + Displacement*. **(b)** Muncul saat pola `TS` 1-bar langsung disertai *displacement body* (`>= 0.70×Smooth ATR`), *FVG* baru, atau *tCISD*. **(c)** Pemicu berkonfirmasi impuls kuat yang memenuhi syarat *displacement* pada jalur `⚡EARLY` maupun `MSS`. |
| `TS-2B` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B (<sumber>)` | **(a)** *Turtle Soup 2-Bar*. **(b)** Muncul saat bar ke-1 menembus level di bawah batas *run* (`<= 1.35×Smooth ATR`), lalu bar ke-2 langsung *close reclaim* ke dalam level. **(c)** Menangkap *stop-hunt* dua candle di sekitar `09:30 NY` / *Macros* agar setup valid tidak terlewat. |
| `TS-2B+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B+Disp (<sumber>)` | **(a)** *Turtle Soup 2-Bar + Displacement*. **(b)** Pola `TS-2B` yang disertai *displacement* / *FVG* / *tCISD* pada bar *reclaim* atau bar lanjutan. **(c)** Menggabungkan penolakan 2-bar dengan impuls institusional untuk membuka `PendingSetup` berkualitas tinggi. |
| `Swp+Disp` | Single & MTF | Garis *Dashed* 1px (`#e65100`) + label `Swp+Disp (<sumber>)` | **(a)** *Sweep + Displacement*. **(b)** Muncul ketika sapuan kembali *reclaim* disertai *displacement* dalam `<= max_reclaim_bars` (`3` bar) tanpa melampaui batas anti-run (`1.35×Smooth ATR`). **(c)** Pemicu alternatif untuk *sweep* multi-bar yang lebih lambat namun tetap tervalidasi impulsnya. |
| `IRL H1 (+)` / `(-)` *(atau `M15`/`4H`/`Daily`)* | Single & MTF | Kotak zona *Dotted* (`#089981` Bull / `#f23645` Bear) | **(a)** *Internal Range Liquidity* (FVG HTF terdekat). **(b)** Muncul dari FVG HTF (`irl_tf_in = "H1"` default) yang belum ter-mitigasi; tetap tampil hingga TF chart `<= irl_tf_in` (`show_irl_tf_ok`). **(c)** Berfungsi ganda sebagai POI `IRL Tap` (Pilar 1) dan target `DOL` berlawanan arah (Pilar 3). |
| `iFVG H1 (+)` / `(-)` `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` *(HTF iFVG)* | Single & MTF | Kotak zona *Dashed* (`#1565c0` jika `[4H+1H ✓]`, `#c67c00` jika `[CB 4H+1H]`, redup jika `[MIX]`) | **(a)** *HTF Inversion Fair Value Gap*. **(b)** Muncul saat FVG HTF pada modul HTF IRL (`show_htf_ifvg=true`) di-*close* tembus sehingga berbalik fungsi; tetap tampil hingga TF chart `<= irl_tf_in`. **(c)** Anotasi konteks S/R HTF & keselarasan bias `4H+1H` untuk membaca area pantulan indeks. |
| `IRL Tap (<TF>)` / `IRL+Disp (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#00838f`) + label `IRL Tap (<TF>)` | **(a)** *Internal Range Liquidity Tap (+ Displacement)*. **(b)** Muncul saat harga memasuki zona HTF IRL (`enable_irl_tap=true`) tanpa menembus batas invalidasinya lalu membentuk *displacement*/FVG/`tCISD` searah bias. **(c)** Pengganti *sweep* (Pilar 1 + syarat POI `⚡EARLY`) pada kondisi tren bersih; skor dibatasi maks `Rank A` (`cap_irl_tap_a=true`). |
| `[CB]` | Single & MTF | Garis & label berwarna `#c67c00` berakhiran `[CB]` | **(a)** *Counter-Bias* (lawan arah bias HTF `4H+1H`). **(b)** Muncul pada sapuan ERL/Sesi (termasuk `RTH H/L` / `NY PM H/L`, atau internal jika `counter_swp_mode = "Semua"`) yang berlawanan dengan `allow_bull`/`allow_bear`. **(c)** **Murni anotasi visual**: tidak membuka `PendingSetup`, tidak memicu `MSS`/`⚡EARLY`, dan tidak menggeser checklist panel. |

### 4.2 Struktur, Konfluensi, Entry & Modifiers

| Tag / Badge | Skrip | Warna / Gaya | Kepanjangan, Logika Kemunculan & Perannya dalam Keputusan Entri |
| :--- | :---: | :--- | :--- |
| `tCISD (<TF>)` | Single & MTF | Garis *Dashed* (`#b45309`) | **(a)** *True Change in State of Delivery*. **(b)** Muncul setelah sweep/IRL Tap ketika *close* menembus harga *open* candle pertama rangkaian candle lawan (`down-run` untuk BUY / `up-run` untuk SELL, mengabaikan doji). **(c)** Memberi `+1` poin Pilar 4, menjadi salah satu syarat wajib `⚡EARLY`, sekaligus kandidat harga limit entry. |
| `iFVG (<TF>) [4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` | Single & MTF | Garis *Dotted* (`#1565c0` searah `4H+1H`, `#c67c00` lawan `4H+1H`, redup jika `MIX`) | **(a)** *LTF Inversion Fair Value Gap*. **(b)** Muncul saat FVG LTF berlawanan arah terbaru (`<= 12` bar, ukuran `>= 0.15×Smooth ATR`) ditembus *close*, otomatis ditandai keselarasan bias `4H+1H`. **(c)** Memberi `+1` poin Pilar 4, syarat `⚡EARLY` bersama `tCISD`, dan kandidat limit entry *polarity-flip*. |
| `MSS (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#089981` BUY / `#d32f2f` SELL) | **(a)** *Market Structure Shift*. **(b)** Muncul saat *close* menembus swing pivot LTF (`3` kiri / `2` kanan) dalam `<= 18` bar setelah sweep/IRL Tap (dan disertai *displacement* jika `req_mss_disp=true`). **(c)** Pemicu utama **Jalur 1 (Protokol Baku)**; mengunci arah, menghitung target `-2.0/-2.5 SD` dari `leg_rng`, dan menerbitkan Order Plan. |
| `FVG50` / `FVG` / `OTE` / `EQ` / `MKT` | Single & MTF | Tag sumber entry pada label `ENTRY` & *tooltip* | **(a)** *50% Consequent Encroachment FVG*, *Outer Edge FVG*, *Optimal Trade Entry (`0.65`)*, *Equilibrium (`50%`)*, *Market Order*. **(b)** Dipilih otomatis sesuai `entry_prio`, `fvg_entry_lvl`, dan `entry_type` setelah lolos validasi rentang `close..SL`. **(c)** Menentukan titik harga tepat tempat garis `ENTRY` dan pemicu `IN ✓` diletakkan (rincian lengkap di Sub-Bab 3.3). |
| `⚡EARLY` | Single & MTF | Prefiks pada label sinyal, `ENTRY`, pin `IN ✓`, panel & alert | **(a)** *Early Entry* (Sebelum `MSS` / Pola *V-Shape*). **(b)** Muncul saat `MSS` belum tembus, tetapi `tCISD + iFVG` (mode Ketat) sudah tembus bersamaan + *displacement* + dalam `KZ✓` (`early_req_kz`) + ada POI HTF (`early_req_poi`). **(c)** Membuka **Jalur 2** lebih awal menggunakan titik limit `iFVG`/`tCISD` terdekat ke `close` (di NASDAQ `conf_ent_buf = Off`) agar tidak tertinggal impuls vertikal `09:30 NY` / *Macro*. |
| `KZ✓` | Single & MTF | Sufiks pada tag sesi (mis. `[NY-AM KZ✓]`, `[NY-PM KZ✓]`, `[MACRO KZ✓]`) | **(a)** *Kill Zone Active*. **(b)** Muncul apabila bar konfirmasi berada di dalam Kill Zone aktif (`LDN`/`NY-AM`/`NY-PM`), Silver Bullet aktif, atau **ICT Macro** aktif (`en_macros=true`). **(c)** Menjadi syarat lolos `early_req_kz=true` dan verifikasi waktu eksekusi institusional indeks AS. |
| `↑UPG` | MTF (`v1.0`) | Sufiks badge MTF & label `UPG→<TF>` | **(a)** *HTF Auto-Upgrade*. **(b)** Muncul saat plan `WAIT RETEST` di TF lebih rendah (`M3`/`M5`) belum terisi lalu TF lebih besar (`M5`/`M15`) mengonfirmasi `MSS` searah (`en_htf_auto_upgrade=true`). **(c)** Membekukan plan TF kecil (`UPG→M15`) dan memindahkan Order Plan ke struktur HTF yang lebih dominan. |
| `[M15←M1]`, `[M5←ERL]`, `[M5]`, `[M15←IRL]` | MTF (`v1.0`) | Badge MTF di sinyal, tooltip & panel | **(a)** Badge asal lintas timeframe `[<MSS_TF>←<Sumber_Sweep>]`. **(b)** Muncul otomatis di setiap sinyal `02_trigger_mtf`: menampilkan `[<MSS_TF>]` jika sweep & MSS di TF sama, atau menyertakan panah asal (`M1`/`M3`/`M5`/`ERL`/`IRL`). **(c)** Memberi transparansi penuh TF mana yang memicu sapuan vs TF mana yang mengonfirmasi eksekusi. |

### 4.3 Mesin GxT Triad SMT (`3 Aset` — Kalibrasi Penuh NASDAQ)

> Pada NASDAQ, `smt_mode = "Triad (GxT: 3 Aset)"` aktif penuh membandingkan **`OANDA:NAS100USD`** (Chart) + **`OANDA:SPX500USD`** (`Comp1`) + **`OANDA:US30USD`** (`Comp2`), sehingga **seluruh tier SMT (`SS ✓`, `SMT BRK`, `MANIP`, `SMT`, `PROX`) aktif**.

| Status / Label SMT | Prioritas | Gaya Garis & Warna | Kepanjangan, Kondisi Kemunculan Persis di Triad 3-Aset & Perannya di Rank |
| :--- | :---: | :--- | :--- |
| `SS ✓` (`4H` / `1H` / `90m`) | **5** *(Tertinggi)* | *Solid* 1px (`#00897b` Bull / `#e53935` Bear) | **(a)** *Strength Switch* (pola *PSP* 2-Bar). **(b)** Muncul dalam 2 bar siklus berturut-turut ketika indeks *leader* yang menyapu level siklus lalu berbalik menutup searah pembalikan, sementara indeks *laggard* mencetak ekstrem baru lalu berlawanan arah. **(c)** Tier SMT terkuat (`+1` poin Pilar 5 dalam `12` bar terakhir). |
| `SMT BRK` (`4H` / `1H` / `90m`) | **4** | *Solid* 1px (`#00897b` / `#e53935`) | **(a)** *SMT Break Reversal* (Khusus Triad 2-vs-1). **(b)** Muncul ketika tepat `2` dari `3` indeks (`NAS100`/`SPX500`/`US30`) menyapu ekstrem siklus lalu sementara `1` indeks bertahan gagal menyapu (`en_smt_break=true`). **(c)** Konfirmasi divergensi kolektif bernilai tinggi (`+1` poin Pilar 5). |
| `MANIP` (`4H` / `1H` / `90m`) | **3** | *Solid* 1px (`#00897b` / `#e53935`) | **(a)** *Manipulation Sweep SMT*. **(b)** Muncul saat `1` indeks menyapu ekstrem siklus lalu, tetapi *close* candle *leader* kembali masuk ke dalam level siklus lalu (*stop-hunt* bersih). **(c)** Memberi `+1` poin Pilar 5 dengan bobot kualitas lebih baik dibanding `SMT` biasa. |
| `SMT` (`4H` / `1H` / `90m`) | **2** | *Solid* 1px (`#00897b` / `#e53935`) | **(a)** *Smart Money Technique* (divergensi standar). **(b)** Muncul saat `1` indeks menyapu ekstrem siklus lalu dan penutupan sudah melewati level tersebut, sementara dua indeks lain belum menyapu. **(c)** Memberi `+1` poin Pilar 5 selama divergensi belum batal (`x SMT`). |
| `PROX` (`4H` / `1H` / `90m`) | **1** | *Solid* 1px (`#c67c00`) | **(a)** *Close Proximity* (`CLOSE PROX`). **(b)** Muncul saat indeks tengah Triad berada sangat dekat (`<= 20%` range siklus lalu) dengan ekstremnya. **(c)** Karena `strict_close_prox=true`, `PROX` hanya peringatan awal & **tidak** memberi poin Pilar 5 sebelum naik menjadi `MANIP`, `SMT BRK`, atau `SS ✓`. |
| `x SMT <4H/1H/90m>` | **Invalid** | *Dotted* transparan (`65%`) | **(a)** *Invalidated SMT*. **(b)** Muncul ketika ketiga indeks (`3/3` `NAS100` + `SPX500` + `US30`) ikut menyapu level siklus lalu sehingga divergensi batal total. **(c)** Garis berubah *dotted* transparan sebagai arsip visual (`rm_inval_smt=false`) dan berhenti memberi poin Pilar 5. |

### 4.4 Order Plan, 5-Pilar Rank & Lifecycle Status

- **Formula 5 Pilar (Skor → Rank `S / A / B / C`)**:
  1. **Trigger Sweep / IRL** (`+1`): Sapuan `ERL`/`Int`/`Sesi`/`RTH` atau `IRL Tap`.
  2. **Struktur Eksekusi** (`+1`): Konfirmasi `MSS` (atau `⚡EARLY`) — bersama Pilar 1 membentuk dasar **Rank C (`2/5`)**.
  3. **Narasi Likuiditas** (`+1`): `ERL->IRL`, `IRL->ERL`, `ERL->ERL`, atau `IRL->IRL` dengan jarak `DOL >= min_dist`.
  4. **Konfluensi PD Array** (`+1`): Terbentuk `tCISD` dan/atau `iFVG` (maks +1 poin).
  5. **Konfluensi SMT** (`+1`): `SS ✓`, `SMT BRK`, `MANIP`, atau `SMT` aktif dalam `12` bar terakhir (`PROX` tidak dihitung).
  - **Skala Rank**: `5/5` = **`S`** *(khusus berbasis Sweep)*, `4/5` = **`A`**, `3/5` = **`B`**, `2/5` = **`C`**.
- **Guard & Label Target**:
  - `⚠ DOL Obs`: muncul jika ada rintangan ERL/HTF IRL sebelum `TP1` berjarak `< 2.0R` (`dol_obs_mode = "Warn Only"`).
  - `◄ ENTRY [<TF>] (<src>) <px> • WAIT` → berubah menjadi `• IN ✓` + pin bar **`IN ✓ [<TF>]`** (atau `IN ✓ ⚡EARLY [<TF>]`) tepat di `(time, plan.entry)` saat order tersentuh.
  - `SL <px>` → berubah menjadi **`BE <px>`** (`#00838f`) setelah TP1 tersentuh dan *close* aman (`be_offset_atr = 0.02×Smooth ATR`).
  - `TP1` & `TP2`: `TP1/TP2 <DOL>`, `<DOL>≈SD ★`, `-2SD` / `-2.5SD`, `Cap 3R` / `Cap 4R`, `Ext`, atau `(ADR)`.
- **Seluruh Status Frozen (Riwayat `keep_hist=true`)**:
  - `UPG→<TF>` *(MTF: digantikan MSS TF lebih besar)*, `MISSED (TP1)` *(harga sentuh TP1 sebelum limit terisi)*, `EXPIRED` *(melewati `max_fill_bars = 30`)*, `EXPIRED (SESS)` *(batal saat NY Lunch `12:00–13:30` / Rollover `16:00–18:00`)*, `INVALID (SL)`, `INVALID (BIAS)`, `NO FILL`, `IN ✓ → HIT TP2 ✓`, `IN ✓ → HIT BE ✓`, `IN ✓ → HIT SL ✗`.

### 4.5 Quarterly Theory (`Sub-Pane Bawah` + `PQ H/L` On-Chart)

| Elemen QT | Lokasi Render | Format Label & Warna Default | Batas TF & Fungsi |
| :--- | :--- | :--- | :--- |
| **Weekly Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1` (Sen), `Q2` (Sel), `Q3` (Rab), `Q4` (Kam), `Fri`, `Other` | Siklus mingguan (`show_qt_weekly=false` default). |
| **Daily 6H Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1 18-00`, `Q2 00-06`, `Q3 06-12`, `Q4 12-18` | Siklus 6-jam berbasis `18:00 NY` (`TF <= 6H`). |
| **90-Min Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1` (`#1e88e5`), `Q2` (`#d97706`), `Q3` (`#00897b`), `Q4` (`#c62828`) | Siklus 90-menit untuk **SSMT Triad** (`TF <= 90m`). |
| **Micro 22.5m Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1/1`..`Q4/4` (pembagi `0-22`, `22-45`, `45-67`, `67-90` mnt) | Sub-kuarter 22.5 menit presisi untuk *timing* open `09:30 NY` & *Macros* (`TF <= M15`). |
| **Garis `PQ H` / `PQ L`** | On-chart (`force_overlay=true`) | Garis *Dashed* `PQ H (<siklus>)` (`#e65100`) & `PQ L (<siklus>)` (`#00838f`) | High & Low kuarter sebelumnya (`90m` default) langsung di chart harga untuk membaca sapuan kuarter/SSMT antar indeks. |

---

## 5. Perbandingan 13 Baris Live Panel (`TRIGGER v6.5` vs `MTF TRIG v1.0`)

| Baris | `TRIGGER v6.5` (`01_trigger_single`) | `MTF TRIG v1.0` (`02_trigger_mtf`) |
| :---: | :--- | :--- |
| **0** | `TRIGGER v6.5 (Min A)` \| `<plan.status>` / `2. WAIT MSS (BUY/SELL)` / `CEK DISPLACE (ANTI-RUN)` / `STANDBY` / `TF > M30 (TURUNKAN)` | `MTF TRIG v1.0 [<tf>]` \| `<plan.status>` / `WAIT MSS (MTF)` / `CEK DISPLACE` / `STANDBY` / `TF > M15 (!)` |
| **1** | `Filter Arah` \| `BUY/SELL (4H+1H)` / `MIXED` / `Manual` / `BOTH` | `HTF Bias` \| `BUY/SELL (4H+1H)` / `MIXED` / `Manual` / `BOTH` |
| **2** | `1. Sweep / IRL` \| `✓ <sw_tag>` / `… Cek Displace` / `○ Wait` *(atau `Aturan LTF` bila TF > batas)* | `MTF Engine` \| `M15>M5>M3 \| LTF 1m: <XX>%` *(peringatan jika `< 80%`)* |
| **3** | `2. MSS (<tf>)` \| `✓ Confirmed (<tf>)` / `⚡ EARLY ...` / `○ Tunggu MSS` | `1. Sweep / IRL` \| `✓ <sw_tag> (<src> <tf>)` / `○ Wait` |
| **4** | `3. Narasi` \| `✓ <narr> (H1)` / `✗ Tidak Ada` | `2. MSS (MTF)` \| `✓ MSS <badge>` / `⚡ EARLY ...` / `○ Wait MSS (<mtf_act>)` |
| **5** | `4. tCISD / iFVG` \| `✓ tCISD` / `iFVG` / `tCISD+iFVG` / `✗ MSS Only` | `3. Narasi & DOL` \| `✓ <narr> → <dol_tag>` / `- (<dol_tag>)` |
| **6** | `5. SMT` \| `✓ <smt>` / `… <PROX>` / `✗ Tidak Ada` / `OFF` | `4. tCISD / iFVG` \| `✓ tCISD` / `iFVG` / `tCISD+iFVG` / `✗ MSS Only` |
| **7** | `DOL Target` \| `<dol_tag> @ <px>` / `StdDev Only` (+ `⚠ DOL Obs`) | `5. SMT Sync` \| `✓ <smt>` / `Sync <tf>: <XX>%` / `OFF` |
| **8** | *(Merged)* `▲ BUY \| RANK S (5/5)` atau `Est. RANK ...` | `Quarter (SSMT)` \| `Q<n> (90m) \| H:<px> L:<px>` |
| **9** | `ENTRY` \| `<px> (<ent_src>)` | *(Merged)* `▲ BUY [S 5/5] [M15←M1]` atau `WAIT MSS -> Trigger Armed` |
| **10** | `SL` / `SL (BE)` \| `<px>` | `ENTRY` \| `<px> [<mss_tf> <ent_src>]` |
| **11** | `<t1_tag>` \| `<tp1> (1:<rr1>)` | `SL` / `SL (BE)` \| `<px>` |
| **12** | `<t2_tag>` \| `<tp2> (1:<rr2>)` | `TP1 / TP2` \| `<tp1> (<rr1>R) \| <tp2> (<rr2>R)` |

---

## 6. Kamus Lengkap Singkatan (*Glosarium*) — Zero Singkatan Tanpa Kepanjangan

### 6.1 Struktur & Waktu

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `ICT` | *Inner Circle Trader* | Metodologi aksi harga berbasis likuiditas, *displacement*, PD Array, dan waktu sesi NY. |
| `HTF` | *Higher Timeframe* | Kerangka waktu lebih tinggi (`1H`, `4H`, `Daily`) untuk membaca bias arah dan zona IRL/ERL utama. |
| `LTF` | *Lower Timeframe* | Kerangka waktu eksekusi (`M1`, `M3`, `M5`, `M15`, `M30`) untuk pemicu sweep dan `MSS`. |
| `MTF` | *Multi-Timeframe* | Arsitektur analisis beberapa TF paralel (`M15 > M5 > M3` + *fallback* `M1`) dalam satu skrip (`02_trigger_mtf`). |
| `TF` | *Timeframe* | Satuan durasi setiap candle pada chart TradingView (`M1`, `M5`, `H1`, `4H`, dst.). |
| `FIFO` | *First-In First-Out* | Sistem antrean *ring-buffer* (`ot_lns`/`ot_lbs`) yang menghapus anotasi paling lama lebih dulu saat batas memori tercapai. |

### 6.2 Likuiditas & Sweep

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `ERL` | *External Range Liquidity* | Likuiditas di tepi luar rentang harga (`ERL Sw H/L`, `RTH H/L`, `NY PM H/L`, `LDN/NY H/L`, `PDH/PDL`, `PWH/PWL`). |
| `IRL` | *Internal Range Liquidity* | Zona *Fair Value Gap* HTF di dalam rentang harga (`IRL H1 (+)/(-)`) sebagai POI pantulan dan target `DOL`. |
| `Int SSL` | *Internal Sell-Side Liquidity* | Titik *swing low* internal (`sw_len = 5`) tempat terkumpulnya stop-loss posisi long (*sell-stops*). |
| `Int BSL` | *Internal Buy-Side Liquidity* | Titik *swing high* internal (`sw_len = 5`) tempat terkumpulnya stop-loss posisi short (*buy-stops*). |
| `ERL Sw H/L` | *External Range Liquidity Swing High / Low* | Pivot swing mayor eksternal aktif yang belum tersapu; memicu sweep `ERL` saat ditembus dan direclaim. |
| `DOL` | *Draw on Liquidity* | Magnet tujuan pergerakan harga berikutnya (ERL, RTH, atau IRL lawan) untuk menentukan `TP1` dan `TP2`. |
| `DOL Obs` | *Draw on Liquidity Obstruction* | Rintangan likuiditas (`ERL`/`HTF IRL`) di jalur menuju `TP1` yang berjarak `< 2.0R` (`⚠ DOL Obs`). |
| `TS` | *Turtle Soup* | Pola sapuan 1-bar: *wick* menembus level likuiditas lalu *close* langsung masuk kembali di bar yang sama. |
| `TS-2B` | *Turtle Soup 2-Bar* | Pola sapuan 2-bar: bar ke-1 menembus level (`<= 1.35×Smooth ATR`), lalu bar ke-2 langsung *close reclaim* ke dalam level. |
| `Swp` | *Sweep* | Penyapuan likuiditas (*stop-hunt*) diikuti *reclaim* ke dalam rentang sebelum batas *anti-run* terlampaui. |
| `Disp` | *Displacement* | Dorongan candle impulsif berbody lebar (`>= 0.70×Smooth ATR`), mencetak *FVG*, atau menembus `tCISD`. |
| `CB` | *Counter-Bias* | Sapuan yang **berlawanan arah dengan bias HTF `4H+1H`**; murni anotasi visual (`#c67c00`) tanpa memicu sinyal. |
| `MIX` | *Mixed* | Kondisi bias `4H` dan `1H` saling berlawanan arah (`htf_bias = 0`), menghentikan sinyal arah otomatis dan menandai `iFVG [MIX]`. |

### 6.3 Struktur & PD Array Tempat Entri

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `MSS` | *Market Structure Shift* | Pergeseran struktur LTF ketika *close* menembus pivot swing (`3` kiri / `2` kanan) setelah sweep/IRL Tap. |
| `BOS` | *Break of Structure* | Penembusan struktur lanjutan searah tren; pada skrip, `MSS` kedua searah setelah sweep baru setara *BOS / continuation*. |
| `PD Array` | *Premium/Discount Array* | Matriks zona harga institusional (`FVG`, `iFVG`, `tCISD`, `OTE`, `EQ`) yang dijadikan pijakan titik entri *retest*. |
| `FVG` | *Fair Value Gap* | Celah ketidakseimbangan 3-candle (`low[0] > high[2]` atau sebaliknya); dipakai juga sebagai tag entri *Outer Edge*. |
| `FVG50` / `CE` | *Fair Value Gap 50% / Consequent Encroachment* | Titik tengah tepat `50%` dari sebuah zona FVG (`(top + bot) / 2`); titik limit default NASDAQ. |
| `iFVG` | *Inversion Fair Value Gap* | FVG lawan yang gagal menahan harga lalu di-*close* tembus sehingga berbalik peran (*polarity flip*). |
| `tCISD` | *True Change in State of Delivery* | Penembusan *close* melewati harga *open* candle awal rangkaian candle lawan (*Order Block* flip). |
| `OTE` | *Optimal Trade Entry* | Titik *retracement* `0.65` (`65%` dari `close` ke `SL`) dalam zona *deep discount/premium*. |
| `EQ` | *Equilibrium* | Titik tengah `50%` dari rentang `(close + SL) / 2` sebagai *fallback* batas wajar limit order. |
| `MKT` | *Market Order* | Eksekusi instan pada harga *close* candle konfirmasi `MSS`/`⚡EARLY` tanpa menunggu *retest*. |

### 6.4 Mesin SMT

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `SMT` | *Smart Money Technique* | Divergensi antar indeks berkorelasi (`NAS100`, `SPX500`, `US30`) ketika satu indeks menyapu ekstrem siklus lalu sementara pembanding gagal. |
| `SSMT` | *Sequential Smart Money Technique* | Divergensi SMT yang diukur berurutan mengikuti batas siklus waktu kuarter `90m` / `1H` / `4H`. |
| `MANIP` | *Manipulation Sweep SMT* | SMT dengan ciri *stop-hunt* bersih: 1 indeks menyapu ekstrem siklus lalu tetapi *close* kembali ke dalam levelnya. |
| `SS ✓` | *Strength Switch* | Pola pembalikan kekuatan 2-bar berurutan (`PSP`) antara indeks *leader* dan *laggard*; tier SMT tertinggi. |
| `PSP` | *Precision Swing Point* | Titik balik sinkron 2-bar lintas indeks yang mendasari deteksi `SS ✓`. |
| `SMT BRK` | *SMT Break Reversal* | Divergensi 2-vs-1 aktif di mode `Triad (3 Aset)` NASDAQ: `2` indeks menyapu ekstrem sementara `1` indeks bertahan. |
| `PROX` | *Close Proximity* | Indeks tengah Triad berada `<= 20%` range siklus dari levelnya (`strict_close_prox=true` menahannya sebelum poin Rank). |

### 6.5 Quarterly Theory, Sesi & Level Makro

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `QT` | *Quarterly Theory* | Pembagian waktu pasar menjadi 4 kuarter (`Q1..Q4`) yang dirender pada *sub-pane* bawah chart. |
| `Q1..Q4` | *Quarter 1–4* | Urutan fase kuarter waktu: `Q1` *Accumulation*, `Q2` *Manipulation*, `Q3` *Distribution*, `Q4` *Continuation/Reversal*. |
| `PQ H / PQ L` | *Previous Quarter High / Low* | Harga tertinggi dan terendah kuarter sebelumnya (`90m` default) yang digambar *dashed* di chart utama untuk audit `SSMT` Triad. |
| `PDH / PDL` | *Previous Day High / Low* | Harga tertinggi & terendah hari perdagangan sebelumnya sebagai level `ERL` dan `DOL`. |
| `PWH / PWL` | *Previous Week High / Low* | Harga tertinggi & terendah pekan sebelumnya sebagai level `ERL` dan `DOL` makro. |
| `RTH` | *Regular Trading Hours* | Jam bursa tunai ekuitas AS (`09:30–16:00 NY`); aktif di NASDAQ (`use_prev_rth_erl = true`) sebagai pemicu sweep & target `DOL`. |
| `TDO` | *True Day Open* | Harga pembukaan hari sebenarnya pada pukul `00:00 NY` (acuan `PO3` harian di `01_compass`). |
| `PO3` | *Power of 3* | Siklus 3 fase ICT (*Accumulation–Manipulation–Distribution*) relatif terhadap `TDO` / pembukaan `09:30 NY`. |
| `NWOG / NDOG` | *New Week / New Day Opening Gap* | Celah harga pembukaan minggu/hari baru (`18:00 NY`) yang dipetakan di `01_compass`. |
| `ADR` | *Average Daily Range* | Rata-rata rentang tinggi-rendah harian (`adr_len = 14`); dipakai oleh opsi `cap_tp_adr` sebagai plafon TP harian. |
| `ATR` | *Average True Range* | Pengukur volatilitas rerata rentang sejati (`Smooth ATR = max(ATR14, 0.8×ATR50)` di NASDAQ) untuk meredam spike `09:30 NY`. |
| `CRT` | *Candle Range Theory* | Teori rentang candle HTF sebelumnya yang dapat dipilih pada mode target `CRT Opposite Range`. |
| `KZ` / `KZ✓` | *Kill Zone* / *Kill Zone Active* | Jendela jam likuiditas tinggi institusional; `KZ✓` menandakan sinyal terbit di dalam Kill Zone / SB / Macro aktif. |
| `ASIA` | *Asia Kill Zone* | Sesi Asia (`20:00–00:00 NY`, default OFF di NASDAQ). |
| `LDN` | *London Kill Zone* | Sesi pembukaan London (`02:00–05:00 NY`, aktif di NASDAQ). |
| `LDNC` | *London Close Kill Zone* | Sesi penutupan London (`10:00–12:00 NY`, default OFF di NASDAQ). |
| `NY-AM` | *New York AM Kill Zone* | Sesi pagi New York (`08:30–11:00 NY` mencakup open tunai `09:30 NY` di NASDAQ). |
| `NY-PM` | *New York PM Kill Zone* | Sesi siang-sore New York (`13:30–16:00 NY`, aktif di NASDAQ). |
| `SB` | *Silver Bullet* | Jendela 1-jam algoritma FVG (`03:00–04:00`, `10:00–11:00`, `14:00–15:00 NY`, mengikuti KZ aktif). |
| `MAC` | *ICT Macro* | Jendela eksekusi algoritma singkat NY (`09:50`, `10:50`, `13:50`, `15:15 NY`, aktif di NASDAQ `en_macros = true`). |

### 6.6 Order Plan & Lifecycle

| Singkatan | Kepanjangan (Asli) | Arti Singkat & Fungsi di Chart |
| :--- | :--- | :--- |
| `ENT` | *Entry* | Harga rencana masuk posisi (juga dipakai sebagai awalan label garis limit historis yang dibekukan). |
| `SL` | *Stop Loss* | Batas harga keluar rugi (`pend.sl_raw` ± `0.12×Smooth ATR`, diperluas min `0.6×Smooth ATR` di NASDAQ) yang membatalkan skenario sweep. |
| `BE` | *Break-Even* | Titik impas (`entry ± 0.02×Smooth ATR`) tempat `SL` digeser setelah `TP1` tercapai untuk mengunci risiko nol. |
| `TP1 / TP2` | *Take Profit 1 / Take Profit 2* | Target ambil untung parsial pertama (`<= 3.0R`) dan target akhir kedua (`<= 4.0R`). |
| `SD` | *Standard Deviation* | Proyeksi kelipatan rentang leg impuls (`-1.0 / -2.0 / -2.5 SD`) untuk menghitung target `TP1`/`TP2`. |
| `R:R` | *Risk-to-Reward Ratio* | Rasio jarak profit (`TP - ENT`) dibagi jarak risiko (`ENT - SL`), minimal `2.0` di NASDAQ. |
| `WAIT` | *Wait Retest* | Status limit order aktif yang sedang menunggu harga kembali menyentuh garis `ENTRY`. |
| `IN ✓` | *Filled / Order Dijemput* | Status & pin bar tanda limit order sudah tersentuh harga secara sah (`bar_index > plan.bar`). |
| `UPG` / `↑UPG` / `UPG→` | *Auto-Upgrade* | Pengalihan otomatis plan `WAIT RETEST` TF kecil ke konfirmasi `MSS` TF lebih besar searah bias (`UPG→M15`). |
| `SESS` | *Session Expiry* | Pembatalan otomatis limit yang belum terisi saat masuk jendela *NY Lunch* (`12:00–13:30`) atau *Rollover* (`16:00–18:00`) (`EXPIRED (SESS)`). |
| `EARLY` / `⚡EARLY` | *Early Entry* | Eksekusi dini sebelum `MSS` penuh untuk menangkap pembalikan *V-Shape* via `tCISD + iFVG` di dalam Kill Zone + POI HTF. |
