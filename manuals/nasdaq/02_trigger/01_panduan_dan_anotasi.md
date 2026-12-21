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
| **HTF Auto-Upgrade** | Tidak ada (`WAIT RETEST` hanya diganti jika setup baru di TF sama). | Aktif (`en_htf_auto_upgrade=true`): limit `M3`/`M5` dibekukan (`UPG→M15`) jika `M15` searah terkonfirmasi. |
| **SMT Replay Feed** | Mengikuti TF chart (`Chart TF`). | Tersedia `smt_feed_tf` (`Chart TF`, `15m`, `30m`, `60m`) untuk menjaga 3-aset Triad SMT tetap hidup jauh ke belakang. |
| **Panel Checklist** | `TRIGGER v6.5` (`2 × 13` baris). | `MTF TRIG v1.0` (`2 × 13` baris, tambah `MTF Engine` & `Quarter (SSMT)`). |

---

## 3. Alur Kerja Eksekusi & Kontrol Bar (`min_annot_bars` vs `max_bars_hist`)

### Alur Eksekusi Langkah-demi-Langkah
```text
1. Sweep / IRL Tap       -> Sapuan Int/ERL/RTH H-L (TS, TS-2B, Swp+Disp) atau sentuhan zona HTF IRL (+Disp)
2. Konfluensi & Triad    -> Terbentuk tCISD/iFVG ([4H+1H ✓]/[CB 4H+1H]/[MIX]) + cek Triad SMT (SS ✓/SMT BRK/MANIP)
3. Konfirmasi Arah       -> ⚡EARLY (jika early_mode aktif + memenuhi KZ/POI) ATAU MSS LTF penuh
4. Pemasangan Plan       -> Limit Retest (FVG 50% CE / tCISD / OTE / EQ) atau Market; SL diperluas ke >= 0.6×Smooth ATR; min_rr >= 2.0
5. Manajemen Live        -> WAIT -> IN ✓ (pin di bar fill) -> TP1 Hit (BE aktif +0.02×ATR) -> TP2 / BE / SL
```

### Perbedaan `min_annot_bars` (`in_annot_win`) vs `max_bars_hist` (`in_window`)
- **`min_annot_bars` (`in_annot_win`, default `500` bar)**: Mengontrol jendela **anotasi *on-track* permanen** (`TS`, `TS-2B`, `Swp+Disp`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`, plus kotak sub-pane QT dan garis `PQ H/L`). Setiap struktur valid di dalam `500` bar terakhir langsung tersimpan ke *ring-buffer* FIFO tanpa terhalang *Rank*, *R:R*, *AVOID*, atau posisi aktif.
- **`max_bars_hist` (`in_window`, default `1500` bar, `0` = semua bar)**: Mengontrol jendela kalkulasi **mesin eksekusi trade, garis Triad SMT, label sinyal (`S/A/B/C`), dan gambar Order Plan (`ENTRY/SL/TP1/TP2`)**. Formula internal `eff_hist = max_bars_hist == 0 ? 0 : math.max(max_bars_hist, min_annot_bars)` memastikan bila `max_bars_hist > 0`, jendela kalkulasi tidak pernah lebih pendek daripada `min_annot_bars`.

---

## 4. Referensi Lengkap Anotasi Chart (`02_trigger`)

### 4.1 Likuiditas, Sweep, HTF IRL & HTF iFVG

| Tag / Anotasi | Skrip | Gaya Garis & Warna Default | Arti & Kondisi Kemunculan |
| :--- | :---: | :--- | :--- |
| `Int SSL` / `Int BSL` | Single & MTF | Garis *Dotted* 1px (`#e65100`; atau `#c67c00` jika `[CB]`) | Likuiditas internal (*pivot swing* `sw_len=5`, maks `2` garis per sisi) yang belum tersapu. |
| `ERL Sw H` / `ERL Sw L` | Single & MTF | Garis *Dashed* 1px (`#1e5fd6`) | *Major Swing High/Low* eksternal yang aktif menunggu sapuan harga. |
| `RTH H/L`, `NY PM H/L`, `LDN/NY H/L`, `PDH/PDL`, `PWH/PWL` | Single & MTF | Dilacak internal oleh mesin sweep & DOL | Level ERL indeks aktif (`use_prev_rth_erl=true` & `en_nypm_kz=true` di NASDAQ) untuk sweep & target `DOL`. |
| `TS` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS (<sumber>)` | **Turtle Soup 1-Bar**: *wick* menembus level likuiditas lalu *close* langsung kembali di dalam level pada bar yang sama (`req_disp_on_ts=false`). |
| `TS+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS+Disp (<sumber>)` | **Turtle Soup + Displacement**: `TS` 1-bar yang langsung disertai *displacement body* (`>= 0.70×Smooth ATR`), *FVG* baru, atau *tCISD*. |
| `TS-2B` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B (<sumber>)` | **Turtle Soup 2-Bar**: bar ke-1 menembus level di bawah batas *run* (`<= 1.35×Smooth ATR`), lalu bar ke-2 langsung *close reclaim* ke dalam level. |
| `TS-2B+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B+Disp (<sumber>)` | **Turtle Soup 2-Bar + Displacement**: pola `TS-2B` yang disertai *displacement* / *FVG* / *tCISD* saat *reclaim* atau setelahnya. |
| `Swp+Disp` | Single & MTF | Garis *Dashed* 1px (`#e65100`) + label `Swp+Disp (<sumber>)` | Sapuan yang kembali *reclaim* + *displacement* dalam `<= max_reclaim_bars` (`3` bar) tanpa melampaui `run_atr_max` (`1.35×Smooth ATR`). |
| `IRL H1 (+)` / `(-)` *(atau `M15`/`4H`/`Daily`)* | Single & MTF | Kotak zona *Dotted* (`#089981` Bull / `#f23645` Bear) | Zona **HTF IRL FVG** terdekat yang belum ter-mitigasi sesuai `irl_tf_in` (`H1` default). Tetap tampil hingga TF chart `<= irl_tf_in`. |
| `iFVG H1 (+)` / `(-)` `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` *(HTF iFVG)* | Single & MTF | Kotak zona *Dashed* (`#1565c0` jika `[4H+1H ✓]`, `#c67c00` jika `[CB 4H+1H]`, redup jika `[MIX]`) | **HTF Inversion FVG** (bagian dari modul HTF IRL, `show_htf_ifvg=true`): FVG HTF yang ditembus *close* dan berbalik fungsi menjadi dukungan/tahanan HTF; tetap tampil hingga TF chart `<= irl_tf_in`. |
| `IRL Tap (<TF>)` / `IRL+Disp (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#00838f`) + label `IRL Tap (<TF>)` | Harga menyentuh zona HTF IRL (`enable_irl_tap=true`) lalu memicu *displacement*/FVG/`tCISD` searah bias (`IRL+Disp` tampil di panel live). |
| `[CB]` | Single & MTF | Garis & label berwarna `#c67c00` berakhiran `[CB]` | **Counter-Bias (Visual Saja)**: sapuan ERL/Sesi (termasuk `RTH H/L` / `NY PM H/L`) berlawanan arah bias HTF. Tidak memicu sinyal maupun menggeser checklist panel. |

### 4.2 Struktur, Konfluensi, Entry & Modifiers

| Tag / Badge | Skrip | Warna / Gaya | Arti & Logika Eksekusi |
| :--- | :---: | :--- | :--- |
| `tCISD (<TF>)` | Single & MTF | Garis *Dashed* (`#b45309`) | **True Change in State of Delivery**: *close* menembus harga *open* rangkaian candle searah terakhir setelah sweep/IRL Tap. |
| `iFVG (<TF>) [4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` | Single & MTF | Garis *Dotted* (`#1565c0` searah `4H+1H`, `#c67c00` lawan `4H+1H`, redup jika `MIX`) | **LTF Inversion FVG**: FVG lawan arah terbaru (`<= 12` bar, `>= 0.15×Smooth ATR`) yang ditembus *close*, otomatis diberi tag keselarasan terhadap bias `4H+1H`. |
| `MSS (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#089981` BUY / `#d32f2f` SELL) | **Market Structure Shift**: *close* menembus swing pivot LTF (`3` kiri / `2` kanan) dalam `<= 18` bar setelah sweep/IRL Tap. |
| `FVG` / `FVG50` / `OTE` / `EQ` / `MKT` | Single & MTF | Tag sumber entry pada label `ENTRY` & *tooltip* | Sumber harga entry: tepi luar FVG (`FVG`), 50% CE FVG (`FVG50` — default NASDAQ), retracement `0.65` (`OTE`), titik tengah range (`EQ`), atau `close` MSS (`MKT`). |
| `⚡EARLY` | Single & MTF | Prefiks pada label sinyal, `ENTRY`, pin `IN ✓`, panel & alert | **Early Entry (Sebelum MSS / V-Shape)**: eksekusi dini via `tCISD`/`iFVG` + *displacement* (`early_mode="iFVG + tCISD (Ketat)"`). Limit memilih level `iFVG` atau `tCISD` terdekat ke `close` (di NASDAQ `conf_ent_buf = Off`), dan tidak menimpa konfirmasi `MSS` penuh berikutnya di `Single`. |
| `KZ✓` | Single & MTF | Sufiks pada tag sesi (mis. `[NY-AM KZ✓]`, `[NY-PM KZ✓]`, `[MACRO KZ✓]`) | Bar sinyal berada di dalam Kill Zone aktif (`LDN`/`NY AM`/`NY PM`), Silver Bullet aktif, atau **ICT Macro** aktif (`en_macros=true`). |
| `↑UPG` | MTF (`v1.0`) | Sufiks badge MTF & label `UPG→<TF>` | **HTF Auto-Upgrade**: plan `WAIT RETEST` di TF kecil dibekukan karena `MSS` TF lebih tinggi searah bias baru saja terkonfirmasi. |
| `[M15←M1]`, `[M5←ERL]`, `[M5]`, `[M15←IRL]` | MTF (`v1.0`) | Badge MTF di sinyal, tooltip & panel | Menunjukkan `[<MSS_TF>]` jika sweep dari TF sama, atau `[<MSS_TF>←<Sumber_Sweep>]` jika MSS dipicu oleh *fallback* `M1`/`M3`/`M5`, `ERL`, atau `IRL`. |

### 4.3 Mesin GxT Triad SMT (`3 Aset` — Kalibrasi Penuh NASDAQ)

> Pada NASDAQ, `smt_mode = "Triad (GxT: 3 Aset)"` aktif penuh membandingkan **`OANDA:NAS100USD`** (Chart) + **`OANDA:SPX500USD`** (`Comp1`) + **`OANDA:US30USD`** (`Comp2`), sehingga **seluruh tier SMT (`SS ✓`, `SMT BRK`, `MANIP`, `SMT`, `PROX`) aktif**.

| Status / Label SMT | Prioritas | Gaya Garis & Warna | Arti & Kondisi Pemicu di Triad 3-Aset |
| :--- | :---: | :--- | :--- |
| `SS ✓` (`4H` / `1H` / `90m`) | **5** *(Tertinggi)* | *Solid* 1px (`#00897b` Bull / `#e53935` Bear) | **Strength Switch (PSP 2-Bar)**: dalam 2 bar siklus berturut-turut, indeks pemimpin yang menyapu level siklus lalu berbalik menutup searah pembalikan, sementara indeks tertinggal mencetak ekstrem baru lalu berlawanan. |
| `SMT BRK` (`4H` / `1H` / `90m`) | **4** | *Solid* 1px (`#00897b` / `#e53935`) | **SMT Break Reversal (Khusus Triad 2-vs-1)**: tepat 2 dari 3 indeks (`NAS100`/`SPX500`/`US30`) menyapu ekstrem siklus lalu sementara 1 indeks bertahan gagal menyapu (`en_smt_break=true`). |
| `MANIP` (`4H` / `1H` / `90m`) | **3** | *Solid* 1px (`#00897b` / `#e53935`) | **Manipulation Sweep**: 1 indeks menyapu ekstrem siklus lalu, tetapi *close* candle *leader* tetap kembali ke dalam level siklus lalu. |
| `SMT` (`4H` / `1H` / `90m`) | **2** | *Solid* 1px (`#00897b` / `#e53935`) | **Divergensi Standar**: 1 indeks menyapu ekstrem siklus lalu dan sudah *close* melewati level tersebut. |
| `PROX` (`4H` / `1H` / `90m`) | **1** | *Solid* 1px (`#c67c00`) | **Close Proximity (`CLOSE PROX`)**: indeks tengah Triad berada sangat dekat (`<= 20%` range siklus lalu) dengan ekstremnya. Karena `strict_close_prox=true`, `PROX` ditahan belum memberi poin Rank sampai naik menjadi `MANIP`, `SMT BRK`, atau `SS ✓`. |
| `x SMT <4H/1H/90m>` | **Invalid** | *Dotted* transparan (`65%`) | Ketiga indeks (`3/3` `NAS100` + `SPX500` + `US30`) ikut menyapu level siklus lalu sehingga divergensi batal total (`rm_inval_smt=false` mempertahankannya sebagai `x SMT`). |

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
  - `UPG→<TF>` *(MTF: digantikan MSS TF lebih besar)*, `MISSED (TP1)`, `EXPIRED` *(melewati `max_fill_bars = 30`)*, `EXPIRED (SESS)` *(batal saat NY Lunch `12:00–13:30` / Rollover `16:00–18:00`)*, `INVALID (SL)`, `INVALID (BIAS)`, `NO FILL`, `IN ✓ → HIT TP2 ✓`, `IN ✓ → HIT BE ✓`, `IN ✓ → HIT SL ✗`.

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
