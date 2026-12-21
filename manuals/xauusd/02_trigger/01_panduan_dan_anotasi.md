# Bagian 1 — Panduan Operasional & Referensi Anotasi (`XAUUSD 02 Trigger`)

## 1. Peran Skrip & Cara Pasang Wajib di TradingView

- **File Bundle (`indicators/`)**:
  - **Single-TF (`v6.5`)**: `pairs/xauusd/indicators/01_trigger_single_xauusd.pine` (`shorttitle="XAU.Trig"`, `150` input, `overlay=false` + `force_overlay=true`).
  - **MTF (`v1.0`)**: `pairs/xauusd/indicators/02_trigger_mtf_xauusd.pine` (`shorttitle="XAU.MTF.I"`, `150` input, `overlay=false` + `force_overlay=true`).
- **Arsitektur Bersih Live Execution**: Kedua indikator **tidak memiliki Gatekeeper** (filter harian/sesi berada di `01_compass_xauusd.pine`) dan **tidak menghitung position sizing** (`0` risiko tersembunyi). Mode `overlay=false` merender pita **Quarterly Theory** di *sub-pane* bawah chart, sementara `force_overlay=true` menggambar seluruh anotasi struktur, likuiditas, SMT, `PQ H/L`, dan rencana entry langsung di chart harga **`FX:XAUUSD`**.
- **Kalibrasi Inti XAUUSD**:
  - **Pair SMT (2 Aset)**: `FX:XAUUSD` (Chart) vs `FX:XAGUSD` (`Comp1`, `inv_comp1=false`, tanpa `Comp2` kecuali diubah ke `Triad`).
  - **Pure ICT Swing SL**: `sl_buf_mode = "Points"` (`0.5` = `$0.50`), `min_sl_atr = 0.0`, `min_sl_action = "Skip Setup"`, `min_sl_pct = 0.10%`.
  - **Buffer Entry `tCISD/iFVG`**: `conf_ent_buf_mode = "Points"`, `conf_ent_buf_val = 1.0` (`10` pips / `$1.00`, di-clamp aman agar limit tidak melewati `close`).
  - **Sesi Aktif Penanda `KZ✓`**: Asia (`2000-0000`), London (`0200-0500`), NY AM (`0700-1000`), LDN Close (`1000-1200`), Silver Bullet (`Ikuti KZ Aktif`); `NY PM` & `Macros` **OFF**.

### Prosedur Pasang Wajib (Jangan Dilewati!)
1. **Wajib Remove & Re-Add untuk Sub-Pane QT Bawah**: Jika di chart sebelumnya terpasang versi lama (`overlay=true`), **hapus (Remove)** indikator lama terlebih dahulu lalu **Add to chart** ulang agar *sub-pane* `Weekly / Daily 6H / 90m / Micro` muncul di bawah chart utama.
2. **Wajib Reset Settings Setelah Update**: Setiap kali mengganti kode di Pine Editor, klik **Settings → Defaults → Reset settings** agar enum TradingView tidak bergeser (khususnya `bias_align_mode = "4H + 1H Aligned"` dan `smt_mode = "Pair (2 Aset)"`).
3. **Pastikan Broker Pembanding Sama**: Chart **`FX:XAUUSD`** dipasangkan dengan **`FX:XAGUSD`** agar sinkronisasi candle 24 jam FX/Metals cocok 100%.

---

## 2. Perbandingan Singkat: Single-TF (`01_trigger_single`) vs MTF (`02_trigger_mtf`)

| Aspek | `01_trigger_single_xauusd.pine` (`v6.5`) | `02_trigger_mtf_xauusd.pine` (`v1.0`) |
| :--- | :--- | :--- |
| **Timeframe Mesin Eksekusi** | 1 mesin pada **TF chart aktif** (`<= max_ltf_in`, default `M30`). | **Multi-TF paralel**: prioritas **`M15 > M5 > M3`** + *fallback* sapuan `M5/M3/M1` via `request.security_lower_tf("1")`. |
| **Penempatan Terbaik** | Chart **`M5`** atau **`M15`** untuk fokus satu struktur bersih. | Chart **`M5`** (`M15 > M5` aktif + `TS (M1)` presisi sama persis seperti chart `M1`). |
| **HTF Auto-Upgrade** | Tidak ada (`WAIT RETEST` hanya diganti jika setup baru di TF sama). | Aktif (`en_htf_auto_upgrade=true`): limit `M3`/`M5` dibekukan (`UPG→M15`) jika `M15` searah terkonfirmasi. |
| **SMT Replay Feed** | Mengikuti TF chart (`Chart TF`). | Tersedia `smt_feed_tf` (`Chart TF`, `15m`, `30m`, `60m`) untuk jangkauan histori 10K bar Essential. |
| **Panel Checklist** | `TRIGGER v6.5` (`2 × 13` baris). | `MTF TRIG v1.0` (`2 × 13` baris, tambah `MTF Engine` & `Quarter (SSMT)`). |

---

## 3. Alur Kerja Eksekusi & Kontrol Bar (`min_annot_bars` vs `max_bars_hist`)

### Alur Eksekusi Langkah-demi-Langkah
```text
1. Sweep / IRL Tap       -> Sapuan Int/ERL/Sesi (TS, TS-2B, Swp+Disp) atau sentuhan zona HTF IRL (+Disp)
2. Konfluensi PD Array   -> Terbentuk tCISD dan/atau iFVG (tag [4H+1H ✓] / [CB 4H+1H] / [MIX])
3. Konfirmasi Arah       -> ⚡EARLY (jika early_mode aktif + memenuhi KZ/POI) ATAU MSS LTF penuh
4. Pemasangan Plan       -> Limit Retest (FVG 50% CE / tCISD+buf / OTE / EQ) atau Market; cek SL >= 0.10% & min_rr >= 2.0
5. Manajemen Live        -> WAIT -> IN ✓ (pin di bar fill) -> TP1 Hit (BE aktif +0.02×ATR) -> TP2 / BE / SL
```

### Perbedaan `min_annot_bars` (`in_annot_win`) vs `max_bars_hist` (`in_window`)
- **`min_annot_bars` (`in_annot_win`, default `500` bar)**: Mengontrol jendela **anotasi *on-track* permanen** (`TS`, `TS-2B`, `Swp+Disp`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`, plus kotak sub-pane QT dan garis `PQ H/L`). Setiap struktur yang terkonfirmasi di dalam `500` bar terakhir **langsung direkam ke *ring-buffer* FIFO** tanpa menunggu *Rank*, *R:R*, *AVOID*, atau status trade aktif.
- **`max_bars_hist` (`in_window`, default `1500` bar, `0` = semua bar)**: Mengontrol jendela kalkulasi **mesin eksekusi trade, garis SMT, label sinyal (`S/A/B/C`), dan gambar Order Plan (`ENTRY/SL/TP1/TP2`)**. Di dalam skrip berlaku `eff_hist = max_bars_hist == 0 ? 0 : math.max(max_bars_hist, min_annot_bars)` — artinya jika `max_bars_hist > 0`, jendela kalkulasi otomatis dinaikkan minimal sama dengan `min_annot_bars` agar anotasi *on-track* tidak pernah terpotong.

---

## 4. Referensi Lengkap Anotasi Chart (`02_trigger`)

### 4.1 Likuiditas, Sweep, HTF IRL & HTF iFVG

| Tag / Anotasi | Skrip | Gaya Garis & Warna Default | Arti & Kondisi Kemunculan |
| :--- | :---: | :--- | :--- |
| `Int SSL` / `Int BSL` | Single & MTF | Garis *Dotted* 1px (`#e65100`; atau `#c67c00` jika `[CB]`) | Likuiditas internal (*pivot swing* `sw_len=5`, maks `2` garis per sisi) yang belum tersapu. |
| `ERL Sw H` / `ERL Sw L` | Single & MTF | Garis *Dashed* 1px (`#1e5fd6`) | *Major Swing High/Low* eksternal (pivot major `> sw_len`) yang aktif menunggu sapuan harga. |
| `Asia/LDN/NY H/L`, `PDH/PDL`, `PWH/PWL` | Single & MTF | Dilacak internal oleh mesin sweep & DOL | Level ERL harian/sesi untuk pemicu sweep & target `DOL` (garis visualnya digambar oleh `01_compass`). |
| `TS` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS (<sumber>)` | **Turtle Soup 1-Bar**: *wick* menembus level likuiditas lalu *close* langsung kembali di dalam level pada bar yang sama (`req_disp_on_ts=false`). |
| `TS+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS+Disp (<sumber>)` | **Turtle Soup + Displacement**: pola `TS` yang langsung disertai *displacement body* (`>= 0.65×ATR`), *FVG* baru, atau *tCISD*. |
| `TS-2B` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B (<sumber>)` | **Turtle Soup 2-Bar**: bar ke-1 menembus level masih di bawah batas *run* (`<= 1.2×ATR`), lalu bar ke-2 langsung *close reclaim* ke dalam level. |
| `TS-2B+Disp` | Single & MTF | Garis *Dashed* 1px (`#ab47bc`) + label `TS-2B+Disp (<sumber>)` | **Turtle Soup 2-Bar + Displacement**: pola `TS-2B` yang disertai *displacement* / *FVG* / *tCISD* saat *reclaim* atau bar lanjutan. |
| `Swp+Disp` | Single & MTF | Garis *Dashed* 1px (`#e65100`) + label `Swp+Disp (<sumber>)` | Sapuan yang kembali *reclaim* + *displacement* dalam `<= max_reclaim_bars` (`3` bar) tanpa melampaui batas `run_atr_max` (`1.2×ATR`). |
| `IRL H1 (+)` / `(-)` *(atau `M15`/`4H`/`Daily`)* | Single & MTF | Kotak zona *Dotted* (`#089981` Bull / `#f23645` Bear) | Zona **HTF IRL FVG** terdekat yang belum ter-mitigasi sesuai `irl_tf_in` (`H1` default). Tetap tampil hingga TF chart `<= irl_tf_in` (mis. `IRL H1` tetap tampil di `M30` & `H1`). |
| `iFVG H1 (+)` / `(-)` `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` *(HTF iFVG)* | Single & MTF | Kotak zona *Dashed* (`#1565c0` jika `[4H+1H ✓]`, `#c67c00` jika `[CB 4H+1H]`, redup jika `[MIX]`) | **HTF Inversion FVG** (bagian dari modul HTF IRL, `show_htf_ifvg=true`): FVG HTF yang di-*close* tembus sehingga berbalik fungsi menjadi zona dukungan/tahanan HTF; tetap tampil hingga TF chart `<= irl_tf_in`. |
| `IRL Tap (<TF>)` / `IRL+Disp (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#00838f`) + label `IRL Tap (<TF>)` | Harga menyentuh zona HTF IRL (`enable_irl_tap=true`) lalu membentuk *displacement*/FVG/`tCISD` searah bias (`IRL+Disp` tampil di panel live). |
| `[CB]` | Single & MTF | Garis & label berwarna `#c67c00` berakhiran `[CB]` | **Counter-Bias (Visual Saja)**: sapuan ERL/Sesi (atau internal bila dipilih di `counter_swp_mode`) berlawanan arah bias HTF. Tidak memicu sinyal maupun menggeser checklist panel. |

### 4.2 Struktur, Konfluensi, Entry & Modifiers

| Tag / Badge | Skrip | Warna / Gaya | Arti & Logika Eksekusi |
| :--- | :---: | :--- | :--- |
| `tCISD (<TF>)` | Single & MTF | Garis *Dashed* (`#b45309`) | **True Change in State of Delivery**: *close* menembus harga *open* rangkaian candle searah terakhir setelah sweep/IRL Tap. |
| `iFVG (<TF>) [4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` | Single & MTF | Garis *Dotted* (`#1565c0` searah `4H+1H`, `#c67c00` lawan `4H+1H`, redup jika `MIX`) | **LTF Inversion FVG**: FVG lawan arah terbaru (`<= 12` bar, ukuran `>= 0.15×ATR`) yang ditembus *close*, otomatis diberi tag keselarasan terhadap bias `4H+1H`. |
| `MSS (<TF>)` | Single & MTF | Garis *Dashed* 1px (`#089981` BUY / `#d32f2f` SELL) | **Market Structure Shift**: *close* menembus swing pivot LTF (`3` kiri / `2` kanan) dalam `<= 18` bar setelah sweep/IRL Tap. |
| `FVG` / `FVG50` / `OTE` / `EQ` / `MKT` | Single & MTF | Tag sumber entry pada label `ENTRY` & *tooltip* | Sumber harga entry: tepi luar FVG (`FVG`), 50% CE FVG (`FVG50` — default XAUUSD), retracement `0.65` (`OTE`), titik tengah range (`EQ`), atau `close` MSS (`MKT`). |
| `⚡EARLY` | Single & MTF | Prefiks pada label sinyal, `ENTRY`, pin `IN ✓`, panel & alert | **Early Entry (Sebelum MSS / V-Shape)**: eksekusi dini via `tCISD`/`iFVG` + *displacement* (`early_mode="iFVG + tCISD (Ketat)"`). Limit memilih level `iFVG` atau `tCISD` terdekat ke `close` + buffer `Points 1.0` (`$1.00`), dan tidak menimpa konfirmasi `MSS` penuh berikutnya di `Single`. |
| `KZ✓` | Single & MTF | Sufiks pada tag sesi (mis. `[NY-AM KZ✓]`, `[LDN/SB KZ✓]`) | Bar sinyal berada di dalam Kill Zone aktif atau Silver Bullet aktif XAUUSD. |
| `↑UPG` | MTF (`v1.0`) | Sufiks badge MTF & label `UPG→<TF>` | **HTF Auto-Upgrade**: plan `WAIT RETEST` di TF kecil dibekukan karena `MSS` TF lebih tinggi searah bias baru saja terkonfirmasi. |
| `[M15←M1]`, `[M5←ERL]`, `[M5]`, `[M15←IRL]` | MTF (`v1.0`) | Badge MTF di sinyal, tooltip & panel | Menunjukkan `[<MSS_TF>]` jika sweep dari TF sama, atau `[<MSS_TF>←<Sumber_Sweep>]` jika MSS dipicu oleh *fallback* `M1`/`M3`/`M5`, `ERL`, atau `IRL`. |

### 4.3 Mesin SMT (`Pair 2 Aset` — Kalibrasi Bawaan XAUUSD)

> Secara default di XAUUSD, `smt_mode = "Pair (2 Aset)"` membandingkan **`FX:XAUUSD` vs `FX:XAGUSD`** (`inv_comp1 = false`). Karena mode default adalah `Pair (2 Aset)`, status khusus Triad (`SMT BRK` 2-vs-1 dan `PROX`) tidak muncul kecuali Anda mengganti `smt_mode` ke `"Triad (GxT: 3 Aset)"` (mengaktifkan `Comp2` = `TVC:DXY`, `inv_comp2 = true`).

| Status / Label SMT | Prioritas | Status di Mode `Pair` (Default XAU) | Arti & Kondisi Pemicu |
| :--- | :---: | :---: | :--- |
| `SS ✓` (`4H` / `1H` / `90m`) | **5** | **Aktif** | **Strength Switch (PSP 2-Bar)**: dalam 2 bar siklus berturut-turut, aset *leader* berbalik menutup searah pembalikan sementara aset *laggard* mencetak ekstrem baru lalu berlawanan. |
| `SMT BRK` (`4H` / `1H` / `90m`) | **4** | Nonaktif *(Khusus `Triad 3 Aset`)* | Tepat 2 dari 3 aset menyapu ekstrem siklus lalu sementara 1 aset bertahan (muncul hanya jika `smt_mode="Triad"`). |
| `MANIP` (`4H` / `1H` / `90m`) | **3** | **Aktif** | 1 aset menyapu ekstrem siklus lalu namun candle penutupan *leader* kembali masuk ke dalam level siklus lalu (stop-hunt bersih). |
| `SMT` (`4H` / `1H` / `90m`) | **2** | **Aktif** | 1 aset menyapu ekstrem siklus lalu dan penutupan sudah melewati level tersebut. |
| `PROX` (`4H` / `1H` / `90m`) | **1** | Nonaktif *(Khusus `Triad 3 Aset`)* | Aset tengah berada `<= 20%` range siklus lalu dari levelnya (`strict_close_prox=true` menahan skor hingga naik ke `MANIP`/`SMT BRK`/`SS ✓`). |
| `x SMT <4H/1H/90m>` | **Invalid** | **Aktif** (`rm_inval_smt=false`) | Seluruh aset (`2/2` pada `Pair`, `3/3` pada `Triad`) ikut menyapu level siklus lalu; garis berubah *dotted* transparan (`65%`). |

### 4.4 Order Plan, 5-Pilar Rank & Lifecycle Status

- **Formula 5 Pilar (Skor → Rank `S / A / B / C`)**:
  1. **Trigger Sweep / IRL** (`+1`): Sapuan `ERL`/`Int`/`Sesi` atau `IRL Tap`.
  2. **Struktur Eksekusi** (`+1`): Konfirmasi `MSS` (atau `⚡EARLY`) — bersama Pilar 1 membentuk dasar **Rank C (`2/5`)**.
  3. **Narasi Likuiditas** (`+1`): Salah satu dari `ERL->IRL`, `IRL->ERL`, `ERL->ERL`, atau `IRL->IRL` dengan target `DOL >= min_dist`.
  4. **Konfluensi PD Array** (`+1`): Terbentuk `tCISD` dan/atau `iFVG` (maks +1 poin).
  5. **Konfluensi SMT** (`+1`): `SS ✓`, `SMT BRK`, `MANIP`, atau `SMT` aktif dalam `12` bar terakhir.
  - **Skala Rank**: `5/5` = **`S`** *(eksklusif berbasis Sweep karena `cap_irl_tap_a=true`)*, `4/5` = **`A`**, `3/5` = **`B`**, `2/5` = **`C`**.
- **Guard & Label Target**:
  - `⚠ DOL Obs`: muncul jika ada rintangan ERL/HTF IRL sebelum `TP1` berjarak `< 2.0R` (`dol_obs_mode = "Warn Only"`).
  - `◄ ENTRY [<TF>] (<src>) <px> • WAIT` → berubah menjadi `• IN ✓` + pin bar **`IN ✓ [<TF>]`** (atau `IN ✓ ⚡EARLY [<TF>]`) tepat di `(time, plan.entry)` saat order tersentuh.
  - `SL <px>` → berubah menjadi **`BE <px>`** (`#00838f`) setelah TP1 tersentuh dan *close* aman (`be_offset_atr = 0.02×ATR`).
  - `TP1` & `TP2`: `TP1/TP2 <DOL>`, `<DOL>≈SD ★` (DOL berimpit dengan SD dalam `0.35×leg_rng`), `-2SD` / `-2.5SD`, `Cap 3R` / `Cap 4R` (plafon universal XAUUSD), `Ext`, atau sufiks `(ADR)`.
- **Seluruh Status Frozen (Riwayat `keep_hist=true`)**:
  - `UPG→<TF>` *(MTF: digantikan MSS TF lebih besar)*, `MISSED (TP1)` *(harga sentuh TP1 sebelum limit terisi)*, `EXPIRED` *(melewati `max_fill_bars = 30`)*, `EXPIRED (SESS)` *(limit batal saat NY Lunch / Rollover)*, `INVALID (SL)` *(harga tembus SL sebelum fill)*, `INVALID (BIAS)` *(bias HTF flip saat `WAIT RETEST`)*, `NO FILL` *(plan lama belum fill saat setup baru terbit)*, `IN ✓ → HIT TP2 ✓`, `IN ✓ → HIT BE ✓`, `IN ✓ → HIT SL ✗`.

### 4.5 Quarterly Theory (`Sub-Pane Bawah` + `PQ H/L` On-Chart)

| Elemen QT | Lokasi Render | Format Label & Warna Default | Batas TF & Fungsi |
| :--- | :--- | :--- | :--- |
| **Weekly Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1` (Sen), `Q2` (Sel), `Q3` (Rab), `Q4` (Kam), `Fri`, `Other` | Siklus mingguan (nonaktif default `show_qt_weekly=false`). |
| **Daily 6H Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1 18-00`, `Q2 00-06`, `Q3 06-12`, `Q4 12-18` | Siklus 6-jam berbasis `18:00 NY` (aktif di `TF <= 6H`). |
| **90-Min Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1` (`#1e88e5`), `Q2` (`#d97706`), `Q3` (`#00897b`), `Q4` (`#c62828`) | Siklus 90-menit untuk verifikasi **SSMT** (aktif di `TF <= 90m`). |
| **Micro 22.5m Cycle** | Sub-pane bawah (`force_overlay=false`) | `Q1/1`..`Q4/4` (pembagi `0-22`, `22-45`, `45-67`, `67-90` mnt) | Sub-kuarter presisi di dalam kuarter 90m (aktif di `TF <= M15`). |
| **Garis `PQ H` / `PQ L`** | On-chart (`force_overlay=true`) | Garis *Dashed* `PQ H (<siklus>)` (`#e65100`) & `PQ L (<siklus>)` (`#00838f`) | High & Low kuarter sebelumnya (`90m` default) langsung di chart harga untuk membaca sapuan kuarter/SSMT. |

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
