# Referensi Lengkap Opsi Input & Anotasi Chart (Semua 5 Skrip Core)

Dokumen ini merupakan referensi kanonik (100% tanpa penghilangan) untuk seluruh **218 variabel input unik**, anotasi chart, status *order plan*, panel *live*, dan *dashboard* statistik di seluruh 5 skrip `core/` dan 10 *pair bundle* (`XAUUSD` & `NASDAQ`).

## Legenda Cakupan Skrip

| Kode | File `core/` | Bundle Pair (`pairs/<pair>/`) | Peran & Mode Chart | Jumlah Input |
| :--- | :--- | :--- | :--- | :---: |
| **`Comp`** | `core/compass_map.pine` (`v3`) | `01_compass_<pair>.pine` | Gatekeeper harian, Kill Zones, PO3, & ERL makro (`overlay=true`) | 64 |
| **`IS`** | `core/trigger_position.pine` (`v6.5`) | `indicators/01_trigger_single_<pair>.pine` | Indikator *Single-TF* + panel QT bawah (`overlay=false`, `force_overlay=true`, tanpa Gatekeeper) | 150 |
| **`IM`** | `core/mtf_trigger.pine` (`v1.0`) | `indicators/02_trigger_mtf_<pair>.pine` | Indikator **MTF** (`M15>M5>M3` MSS + fallback 1m) + panel QT bawah (`overlay=false`, tanpa Gatekeeper) | 150 |
| **`SS`** | `core/backtest_lite.pine` (`v3.3`) | `strategies/01_backtest_single_<pair>.pine` | `strategy()` *Single-TF* 10K bar + 3-Sesi + *Dashboard* 18-baris (`overlay=true`) | 113 |
| **`SM`** | `core/mtf_backtest.pine` (`v1.1`) | `strategies/02_backtest_mtf_<pair>.pine` | `strategy()` **MTF** 10K bar + *Ribbon* QT on-chart + *Dashboard* 22-baris (`overlay=true`) | 122 |

> **Catatan Konvensi Default & Preset**: Pada Bagian B, nilai default di kolom **Default (Core / XAU / NQ)** menulis `Core` terlebih dahulu; nilai **`XAU`** dan **`NQ`** dicantumkan jika `pairs/{xauusd,nasdaq}/preset.yaml` atau `scripts/build_pairs.py` mengganti default `core/`. Perbedaan default antar skrip (mis. `IS`/`IM` vs `SS`/`SM`) juga ditandai eksplisit.

---

## Bagian A — Referensi Lengkap Anotasi Chart, Status, Panel & Dashboard

### A.1 Likuiditas, Sweep & Trigger (`IS`, `IM`, `SS`, `SM`)

| Tag / Anotasi di Chart | Skrip | Gaya Garis & Warna Default | Arti & Kondisi Kemunculan |
| :--- | :--- | :--- | :--- |
| `Int SSL` / `Int BSL` | `IS`, `IM` | Garis *Dotted* 1px (`col_trig` `#e65100`; atau `col_warn` `#c67c00` jika visual counter-bias) | Likuiditas internal (*pivot swing* dengan panjang `sw_len` kiri/kanan, maks `max_int_liq` garis per sisi) di sisi *Sell-Side* (low) atau *Buy-Side* (high) yang belum tersapu. |
| `ERL Sw H` / `ERL Sw L` | `IS`, `IM` | Garis *Dashed* 1px (`col_erl` `#1e5fd6`) | *Major Swing High/Low* eksternal (pivot major lebih besar dari internal) yang aktif menunggu sapuan harga. |
| `Asia H/L`, `LDN H/L`, `NY H/L`, `NY PM H/L`, `RTH H/L`, `PDH/PDL`, `PWH/PWL` | Semua (`Comp` tampilkan garis; `IS`/`IM`/`SS`/`SM` lacak sweep) | `Comp`: *Solid* (`PWH/L`, `PDH/L`, `RTH H/L`) / *Dashed* (Sesi) sesuai warna sesi; saat tersapu & `active_only=false` berubah *Dotted* + prefiks `x <ERL>` | Level likuiditas eksternal harian/mingguan/sesi (`Prev RTH` aktif bila `use_prev_rth_erl` / `show_prev_rth` = `true`; `NY PM` aktif bila `en_nypm_kz` / `show_nypm_hl` = `true`). |
| `TS` | `IS`, `IM`, `SS`, `SM` | Garis *Dashed* 1px (`col_ts` `#ab47bc`) + label `TS (<sumber>)` | **Turtle Soup** 1-bar: harga menembus level likuiditas dengan *wick* lalu langsung *close* kembali di dalam level pada bar yang sama (jika `req_disp_on_ts=false`). |
| `TS+Disp` | `IS`, `IM`, `SS`, `SM` | Garis *Dashed* 1px (`col_ts` `#ab47bc`) + label `TS+Disp (<sumber>)` | **Turtle Soup + Displacement**: *Turtle Soup* 1-bar yang langsung disertai *displacement body*, *FVG* baru, atau *tCISD* pada bar validasi (atau saat `PendingSetup` aktif mendapat *displacement* lanjutan). |
| `TS-2B` | `IS`, `IM` | Garis *Dashed* 1px (`col_ts` `#ab47bc`) + label `TS-2B (<sumber>)` | **Turtle Soup 2-Bar**: bar pertama menembus level tanpa melewati batas *run* (`run_atr_max`), lalu bar berikutnya (`cand.bar + 1`) langsung *close* reclaim kembali ke dalam level (tanpa wajib *displacement* bila `req_disp_on_ts=false`). |
| `TS-2B+Disp` | `IS`, `IM` | Garis *Dashed* 1px (`col_ts` `#ab47bc`) + label `TS-2B+Disp (<sumber>)` | **Turtle Soup 2-Bar + Displacement**: pola `TS-2B` yang disertai *displacement*, *FVG*, atau *tCISD* saat *reclaim* atau setelahnya. |
| `Swp+Disp` | `IS`, `IM`, `SS`, `SM` | Garis *Dashed* 1px (`col_trig` `#e65100`) + label `Swp+Disp (<sumber>)` | Sapuan likuiditas yang tidak *reclaim* pada 1–2 bar pertama, tetapi kembali *reclaim* + *displacement* dalam batas `<= max_reclaim_bars` tanpa melanggar batas *run*. |
| `IRL H1 (+)`, `IRL M15 (+)`, `IRL 4H (+)`, `IRL Daily (+)` / `(-)` | `IS`, `IM` | Kotak zona *Dotted* (`col_bull` `#089981` untuk `+` Bullish, `col_bear` `#f23645` untuk `-` Bearish) | *Fair Value Gap* (FVG) HTF terdekat yang belum ter-mitigasi sesuai `irl_tf_in` (`M15`, `H1`, `4H`, `Daily`). Tetap tampil hingga chart TF `<= irl_tf_in` (mis. `IRL H1` tetap tampil di `M30` dan `H1`). |
| `iFVG H1 (+)` / `(-)` `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` | `IS`, `IM` | Kotak zona *Dashed* (`col_ifvg` jika `[4H+1H ✓]`, `col_warn` jika `[CB 4H+1H]`, redup jika `[MIX]`) | **HTF Inversion FVG** (bagian dari HTF IRL): dipromosikan otomatis saat FVG HTF di-*close* tembus, tetap aktif sampai di-*close* tembus balik oleh HTF, dan tampil hingga chart TF `<= irl_tf_in` (`show_htf_ifvg=true`). |
| `IRL Tap (<TF>)` / `IRL+Disp (<TF>)` | `IS`, `IM`, `SS`, `SM` | Garis *Dashed* 1px (`col_entry` `#00838f`) + label `IRL Tap (<TF>)` / `✓ IRL+Disp (<TF>)` | Harga menyentuh zona *HTF IRL FVG* (`enable_irl_tap=true`) tanpa invalidasi dan menghasilkan *displacement* / *FVG* / *tCISD* ke arah bias (label *on-track* memakai `IRL Tap (<TF>)`; status *trigger/panel/tooltip* menampilkan `IRL+Disp (<TF>)`). |
| `[CB]` | `IS`, `IM` | Garis & label diwarnai `col_warn` (`#c67c00`) dengan akhiran `[CB]` | **Counter-Bias (Visual Saja)**: sapuan ERL/sesi (atau internal jika `counter_swp_mode="Semua (ERL + Internal)"`) yang berlawanan dengan arah bias HTF. Tidak pernah memicu sinyal, `PendingSetup`, atau menggeser checklist panel. |

---

### A.2 Struktur, Konfluensi, Entry & Modifiers

| Tag / Badge | Skrip | Warna / Gaya | Arti & Logika Eksekusi |
| :--- | :--- | :--- | :--- |
| `tCISD (<TF>)` | `IS`, `IM`, `SS`, `SM` | `IS`/`IM`: *Dashed* (`col_tcisd` `#b45309`); `SS`/`SM`: *Dashed* (oranye/kuning) | **True Change in State of Delivery**: *close* menembus harga *open* rangkaian candle searah terakhir (*down-run* untuk BUY, *up-run* untuk SELL) setelah *sweep*/*IRL Tap*. |
| `iFVG (<TF>) [4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` | `IS`, `IM`, `SS`, `SM` | `IS`/`IM`: *Dotted* (`col_ifvg` jika searah `4H+1H`, `col_warn` jika lawan bias, redup jika `MIX`); `SS`/`SM`: *Dotted* | **Inversion FVG**: FVG lawan arah terbaru (usia `<= fvg_lookback` bar, ukuran `>= min_fvg_atr × ATR`) yang ditembus oleh *close* searah setup. Di indikator (`IS`/`IM`), otomatis menampilkan tag keselarasan terhadap bias aktual `4H + 1H`. |
| `MSS (<TF>)` | `IS`, `IM`, `SS`, `SM` | *Dashed* 1px (`col_mss_b` `#089981` BUY / `col_mss_s` `#d32f2f` SELL) | **Market Structure Shift**: *close* menembus *swing pivot* LTF (`mss_left`/`mss_right`) setelah *sweep*/*IRL Tap* (dalam `<= max_wait_mss` bar; wajib *displacement* jika `req_mss_disp=true`). |
| `FVG` | `IS`, `IM`, `SS`, `SM` | Tag sumber entry pada label garis `ENTRY` & *tooltip* | Sumber *limit entry* dari tepi luar FVG (*Outer Edge*) ketika `fvg_entry_lvl = "Outer Edge"`. |
| `FVG50` | `IS`, `IM`, `SS`, `SM` | Tag sumber entry pada label garis `ENTRY` & *tooltip* | Sumber *limit entry* dari titik tengah FVG (*Consequent Encroachment* 50%) ketika `fvg_entry_lvl = "50% CE"`. |
| `OTE` | `IS`, `IM`, `SS`, `SM` | Tag sumber entry pada label garis `ENTRY` & *tooltip* | Sumber *limit entry* pada rasio 0.65 retracement (`sl_p + (close - sl_p) × 0.35`) ketika `fvg_entry_lvl = "OTE (0.65)"`. |
| `EQ` | `IS`, `IM`, `SS`, `SM` | Tag sumber entry (fallback `entry_prio != "tCISD / iFVG Saja"`) | Titik tengah range `(close + SL) × 0.5` dipakai saat FVG/`tCISD`/`iFVG` tidak tersedia di dalam jarak valid. |
| `MKT` | `IS`, `IM`, `SS`, `SM` | Tag sumber entry saat `entry_type = "Market (Close MSS)"` | Eksekusi langsung pada harga *close* bar konfirmasi MSS (atau *Early Entry*). |
| `⚡EARLY` | `IS`, `IM` | Prefiks di label sinyal, garis `ENTRY`, pin `IN ✓`, panel, & alert | **Early Entry (Sebelum MSS / V-Shape)**: sinyal dieksekusi lebih awal via `tCISD`/`iFVG` + *displacement* sebelum *swing* MSS ditembus (dikontrol `early_mode`, `early_req_kz`, `early_req_poi`). *Limit entry* memakai `iFVG` atau `tCISD` yang paling dekat ke `close` (+ `conf_ent_buf`), dan `WAIT` `EARLY` tidak menimpa konfirmasi `MSS` penuh berikutnya kecuali pada upgrade HTF di `IM`. |
| `KZ✓` | `IS`, `IM` | Sufiks pada tag sesi (mis. `[NY-AM KZ✓]`, `[LDN/SB KZ✓]`) | Menandakan bar terbentuknya sinyal berada di dalam Kill Zone aktif, Silver Bullet aktif, atau ICT Macro aktif (`in_kz_now = true`). |
| `↑UPG` | `IM`, `SM` | Sufiks pada badge MTF & label `UPG→<TF>` di chart | **HTF Auto-Upgrade**: *limit order* `WAIT RETEST` di TF lebih kecil (mis. `M3`/`M5`) dibekukan/dibatalkan karena TF MSS yang lebih tinggi (mis. `M5`/`M15`) dari searah bias baru saja terkonfirmasi (`en_htf_auto_upgrade=true`). |
| `[M15←M1]`, `[M5←ERL]`, `[M5]`, `[M15←IRL]` | `IM`, `SM` | Badge MTF di label sinyal, tooltip, panel (`IM`), & CSV `ord_cmt` (`SM`) | Format `[<MSS_TF>]` jika *sweep* berasal dari TF yang sama, atau `[<MSS_TF>←<Sumber_Sweep>]` jika MSS dipicu oleh *fallback* LTF (`M1`/`M3`/`M5`), `ERL`, atau `IRL`. |

---

### A.3 Mesin GxT Triad SMT (`IS`, `IM`, `SS`, `SM`)

| Status / Label SMT | Prioritas | Gaya Garis & Warna | Kondisi Pemicu & Arti |
| :--- | :---: | :--- | :--- |
| `SS ✓` (`4H` / `1H` / `90m`) | 5 (Tertinggi) | *Solid* 1px (`col_smt_b` `#00897b` / `col_smt_s` `#e53935`) | **Strength Switch (PSP 2-Bar)**: dalam 2 bar berturut-turut, aset pemimpin (*leader* yang sudah menyapu level siklus lalu) berbalik menutup searah pembalikan, sementara aset tertinggal (*laggard*) membuat ekstrem baru lalu tetap berlawanan (*Precision Swing Point* 2-bar, `en_strength_sw=true`). |
| `SMT BRK` (`4H` / `1H` / `90m`) | 4 | *Solid* 1px (`col_smt_b` / `col_smt_s`) | **SMT Break Reversal (Khusus Mode `Triad 3 Aset`)**: tepat 2 dari 3 aset menyapu ekstrem siklus lalu sementara 1 aset bertahan tidak menyapu (`en_smt_break=true`). |
| `MANIP` (`4H` / `1H` / `90m`) | 3 | *Solid* 1px (`col_smt_b` / `col_smt_s`) | **Manipulation Sweep**: 1 aset menyapu ekstrem siklus lalu, tetapi candle penutupan *leader* masih kembali di dalam level siklus lalu (indikasi stop-hunt/manipulasi bersih). |
| `SMT` (`4H` / `1H` / `90m`) | 2 | *Solid* 1px (`col_smt_b` / `col_smt_s`) | **Divergensi Standar**: 1 aset menyapu ekstrem siklus lalu dan sudah terjadi *close* melewati level siklus lalu, atau kondisi *non-close-prox* standar. |
| `PROX` (`4H` / `1H` / `90m`) | 1 | *Solid* 1px (`col_warn` `#c67c00`) | **Close Proximity (`CLOSE PROX`)**: dalam mode `Triad`, aset tengah berada sangat dekat (`<= smt_prox_pct%` dari range siklus lalu) dengan levelnya. Jika `strict_close_prox=true`, status `PROX` **belum dihitung terkonfirmasi** sampai naik menjadi `MANIP`, `SMT BRK`, atau `SS ✓`. |
| `x SMT <4H/1H/90m>` | Invalid | *Dotted* 1px transparan (`65%`) | Seluruh aset (`2/2` pada `Pair` atau `3/3` pada `Triad`) ikut menyapu level siklus lalu sehingga divergensi batal total. Garis langsung dihapus jika `rm_inval_smt=true` (default `true` di `SS`/`SM`, `false` di `IS`/`IM`). |

**Ringkasan Siklus & Mode SMT**:
- **Cycle Tags**: `4H` (siklus 4 jam, nonaktif otomatis di chart `> 4H`), `1H` (siklus 1 jam, nonaktif di chart `> 1H`), `90m` (siklus 90 menit berbasis anchor 18:00 NY, nonaktif di chart `> 90m` atau saat `smt_feed_tf = "60m"`).
- **Perbedaan `Pair (2 Aset)` vs `Triad (GxT: 3 Aset)`**:
  - `Pair (2 Aset)`: membandingkan Chart (`Asset 0`) vs `Comp1` (`sym_comp1`, mis. `FX:XAGUSD` untuk XAUUSD). Invalid jika `2/2` menyapu; tidak menghasilkan `SMT BRK` atau `PROX`.
  - `Triad (GxT: 3 Aset)`: membandingkan Chart (`Asset 0`) + `Comp1` (`sym_comp1`) + `Comp2` (`sym_comp2`, mis. `OANDA:SPX500USD` + `OANDA:US30USD` untuk NASDAQ). Mendukung `PROX` (aset tengah dekat level), `SMT BRK` (2-vs-1 sweep), dan `SS ✓` lintas 3 aset; invalid hanya jika `3/3` menyapu.

---

### A.4 Order Plan, Lifecycle Status, Rank Scoring & Signal Labels

#### 1. Anatomi Label Sinyal & Formula Scoring 5 Pilar
Format label sinyal di chart:
- `IS`: `▲ [S] BUY [NY-AM KZ✓] | ERL->IRL +SMT [⚠ DOL Obs]` (atau `▼ [A] SELL ...`, tambah `⚡EARLY` jika Early Entry).
- `IM`: `▲ [S] BUY [M15←M1] [NY-AM KZ✓] | ERL->IRL +SMT [⚠ DOL Obs]`.
- `SS` / `SM`: `▲ [S] BUY` / `▼ [A] SELL` + badge MTF (`SM`) + `[<Sesi>]` + `| <Narasi>` + `+SMT` + `[⚠ DOL Obs]`.

| Pilar | Syarat (+1 Poin) | Catatan & Batas Skor |
| :--- | :--- | :--- |
| **1. Trigger Sweep / IRL** | Sweep `ERL` / `Int` / `Session` valid (via `TS`, `TS-2B`, `Swp+Disp`), atau `IRL Tap` | Wajib ada sebagai pemicu awal. |
| **2. Struktur Eksekusi** | Konfirmasi `MSS` pada LTF valid (atau `⚡EARLY` di `IS`/`IM`) | Bersama Pilar 1 membentuk dasar minimal **2/5 (Rank C)**. |
| **3. Narasi Likuiditas** | Terbentuk narasi valid: `ERL->IRL`, `IRL->ERL`, `ERL->ERL`, atau `IRL->IRL` | Membutuhkan target DOL di sisi berlawanan dengan jarak `>= min_dist`. |
| **4. Konfluensi PD Array** | Terdapat `tCISD` dan/atau `iFVG` sebelum/saat eksekusi | `tCISD+iFVG` tetap dihitung +1 pilar (maks 1 poin pada pilar 4). |
| **5. Konfluensi SMT** | `get_smt_confluence` aktif (`SS ✓`, `SMT BRK`, `MANIP`, atau `SMT` dalam `smt_window`) | `PROX` tidak memberi poin jika `strict_close_prox=true`. |

**Konversi Skor → Rank**: `5/5` = **`S`** (wajib berasal dari *Sweep*, karena `cap_irl_tap_a=true` membatasi `IRL Tap` maks `4/5`), `4/5` = **`A`**, `3/5` = **`B`**, `2/5` = **`C`**.

#### 2. Tag Narasi, Guard & Target TP/SL
- **Tag Narasi**: `ERL->IRL` (sapu likuiditas eksternal menuju FVG HTF lawan), `IRL->ERL` (pantulan FVG HTF menuju ERL/Swing lawan), `ERL->ERL` (dari ERL menuju ERL lawan), `IRL->IRL` (dari IRL menuju IRL lawan).
- **Tag Guard**: `+SMT` (ada konfluensi SMT valid), `⚠ DOL Obs` (terdapat rintangan ERL/IRL berjarak `< min_rr` sebelum TP1 ketika `dol_obs_mode = "Warn Only"`).
- **Label Target & SL**:
  - `SL <px>` (garis *dotted* merah `col_bear`) → berubah menjadi `BE <px>` (garis *dotted* `col_entry` `#00838f`) setelah *True Break-Even* aktif (`be_trigger_mode`).
  - `TP1`: `TP1 <DOL>` (target DOL sebelum `-2 SD`), `TP1 <DOL>≈SD ★` (DOL berimpit dengan `-2 SD` dalam toleransi `0.35 × leg_rng`), `TP1 -<sd_tp1>SD`, `TP1 50%` (mode CRT), `TP1 Cap <X>R` (terpotong `max_tp1_rr`), dengan sufiks ` (ADR)` jika terpotong sisa ADR (`cap_tp_adr=true`).
  - `TP2`: `TP2 <DOL>`, `TP2 <DOL>≈SD ★`, `TP2 -<sd_tp2>SD`, `TP2 Ext` (diperluas saat TP1 `≈SD ★`), `TP2 CRT`, `TP2 Cap <X>R` (terpotong `max_tp2_rr`), dengan sufiks ` (ADR)` jika `cap_tp_adr=true`.

#### 3. Lifecycle Status Aktif & Frozen (`IS`, `IM`, `SS`, `SM`)

| Fase | Label di Garis Entry / Pin / Panel | Arti & Transisi |
| :--- | :--- | :--- |
| **Live Menunggu Limit** | `◄ ENTRY [<TF>] (<src>) <px> • WAIT` (`IS`/`IM`); `ENT [<TF>] (<src>) <px>` (`SS`/`SM`); status `WAIT RETEST` | *Limit order* terpasang, belum tersentuh harga. Garis aktif diperpanjang ke kanan (`extend_bars` pada indikator). |
| **Live Terisi (Market/Limit)** | `◄ ENTRY ... • IN ✓` + pin bar fill `IN ✓ [<TF>]` (atau `IN ✓ ⚡EARLY [<TF>]`) + label sinyal ditambah `\| IN ✓`; status `ACTIVE (MKT)` / `FILLED ✓` | Harga menyentuh *entry* (`hit_entry`) atau masuk via `Market`. Pada `IS`/`IM`, pin `IN ✓ [<TF>]` ditancapkan tepat di `(time, plan.entry)`. |
| **Live Proteksi BE / TP1** | Status `BE (1:1 R)`, `TP1 HIT (BE)`, atau `TP1 HIT (HOLD)` | Harga menyentuh `1:1 R` atau `TP1`. Jika `be_trigger_mode != "Off"` dan *close* bar aman melewati level BE (`be_safe`), SL geser ke `BE <px>`. |
| **Frozen: Upgrade MTF** | `ENT [<TF>] (<src>) • UPG→<TF>` + label `UPG→<TF>` (`IM`, `SM`) | Plan `WAIT RETEST` dibekukan karena MSS TF lebih tinggi terkonfirmasi searah bias (`en_htf_auto_upgrade=true`). |
| **Frozen: TP1 Tanpa Fill** | `ENT [<TF>] (<src>) • MISSED (TP1)` | Harga mencapai `TP1` sebelum menyentuh limit `ENTRY`; order dibatalkan. |
| **Frozen: Kadaluarsa** | `• EXPIRED` / `• EXPIRED (SESS)` / `• EXPIRED (WIN)` (`SS`/`SM`) | Limit kadaluarsa karena melewati `max_fill_bars`, masuk *NY Lunch/Rollover* (`sess_exp_limit`), atau keluar jendela backtest (`EXPIRED (WIN)`). |
| **Frozen: Batal SL / Bias** | `• INVALID (SL)` / `• INVALID (BIAS)` | Harga menembus SL sebelum terisi (`INVALID (SL)`), atau bias HTF berbalik sesuai `bias_inval_mode` saat masih `WAIT RETEST` (`INVALID (BIAS)`). |
| **Frozen: Diganti Plan Baru** | `• NO FILL` | Plan `WAIT RETEST` sebelumnya belum terisi lalu dibekukan saat setup baru dibuka (`keep_hist=true`). |
| **Frozen: Selesai (Closed)** | `• IN ✓ → HIT TP2 ✓` (`HIT TP1 ✓` di `SS`/`SM` jika `tp1_qty_pct=100`), `• IN ✓ → HIT BE ✓`, `• IN ✓ → HIT SL ✗` | Trade selesai mengenai TP2, BE, atau SL. Di `IS`/`IM`, label `lb_end` di tepi non-level disembunyikan bila `lb_ent` sudah menampilkan alasan tutup agar chart bersih. |

---

### A.5 Quarterly Theory (`IS`, `IM`, `SS`, `SM`)

| Elemen QT | Skrip & Lokasi Render | Format Label / Warna | Fungsi & Batas TF |
| :--- | :--- | :--- | :--- |
| **Weekly Cycle** | `IS`, `IM` (Sub-pane bawah, `force_overlay=false`) | `Q1` (Sen), `Q2` (Sel), `Q3` (Rab), `Q4` (Kam), `Fri` (Jum), `Other` (Min/Sab) | Peta siklus mingguan (aktif bila `show_qt_weekly=true`). |
| **Daily 6H Cycle** | `IS`, `IM` (Sub-pane bawah) | `Q1 18-00`, `Q2 00-06`, `Q3 06-12`, `Q4 12-18` | Peta siklus harian 6-jam berbasis 18:00 NY (`show_qt_daily=true`, TF `<= 6H`). |
| **90-Min Cycle** | `IS`, `IM` (Sub-pane bawah) | `Q1`, `Q2`, `Q3`, `Q4` | Siklus 90-menit untuk verifikasi **SSMT** antar aset (`show_qt_90m=true`, TF `<= 90m`). |
| **Micro 22.5m Cycle** | `IS`, `IM` (Sub-pane bawah) | `Q1/1`..`Q4/4` (`sub_q / q90_num`; pembagi `0-22`, `22-45`, `45-67`, `67-90` menit) | Sub-kuarter 22.5 menit di dalam kuarter 90m (`show_qt_micro=true`, TF `<= M15`). |
| **Garis `PQ H` / `PQ L`** | `IS`, `IM`, `SS`, `SM` (On-chart, `force_overlay=true`) | Garis *Dashed* + label `PQ H (<siklus>)` / `PQ L (<siklus>)` (`col_pq_h` `#e65100`, `col_pq_l` `#00838f` di `IS`/`IM`) | High & Low kuarter sebelumnya (`90m`, `Daily (6H)`, `1H`, `4H`) langsung di chart utama untuk mendeteksi sapuan kuarter/SSMT. |
| **On-Chart `Q1..Q4` Ribbon** | `SS`, `SM` (On-chart di bawah candle terendah, `overlay=true`) | `Q1..Q4`, `Q1 ASIA`..`Q4 PM`, atau `4H-1`..`4H-6` (`show_q_box=true`); plus garis vertikal putus-putus opsional (`show_q_vline`) | Pita kotak kuarter horizontal langsung di chart utama strategi (warna abu `#787b86` Q1, oranye `#ff9800` Q2, hijau `#089981` Q3, biru `#42a5f5` Q4). |

---

### A.6 Anotasi Khusus `01_compass` (Peta Makro, PO3, Sesi & ERL)

| Anotasi / Elemen | Gaya & Warna Default | Penjelasan & Opsi Pengontrol |
| :--- | :--- | :--- |
| `TDO` | Garis *Dashed* (`col_tdo` `#b2b5be`) | **True Day Open (`00:00 NY`)** sebagai jangkar Power of 3 (*Discount* di bawah TDO, *Premium* di atas TDO); `show_tdo`. |
| `08:20 O` / `08:30 O` / `09:30 O` | `08:20 O` & `08:30 O`: *Dotted*; `09:30 O`: *Dashed* (`col_open` `#ffd54f`) | Anchor sesi NY: **COMEX Gold (`08:20 NY`)**, **US Macro/News (`08:30 NY`)**, **Equity Cash Open (`09:30 NY`)**; `show_open_0820`, `show_open_0830`, `show_open_0930`. |
| `NWOG` / `NDOG` | Garis *Dotted* (`col_gap` `#9575cd`) | **New Week Opening Gap** (harga open mingguan) & **New Day Opening Gap** (harga open harian); `show_nwog_ndog`. |
| `ADR H/L` / `ADR (14D)` | Baris panel kanan atas *(catatan: `01_compass` tidak menggambar garis `ADR H/L` di chart)* | Menampilkan `%` rentang hari ini terhadap `ADR(adr_len)` beserta nilai `(today_rng / d_adr)`. |
| `PWH` / `PWL`, `PDH` / `PDL` | Garis *Solid* 1px (`col_pw` `#ab47bc`, `col_pd` `#2962ff`) | High/Low minggu lalu & hari lalu; berubah `x PWH` / `x PDH` (*Dotted* redup) saat tersapu jika `active_only=false`. |
| `Asia H/L`, `LDN H/L`, `NY H/L`, `NY PM H/L`, `RTH H/L` | Sesi: *Dashed*; `RTH H/L`: *Solid* sesuai `col_asia`/`col_ldn`/`col_ny`/`col_nypm`/`col_rth` | High/Low masing-masing sesi setelah sesi selesai; `Prev RTH` (`09:30–16:00 NY`) dan `NY PM` aktif default untuk NASDAQ. |
| Label & Shading Sesi (`ASIA KZ`, `LDN KZ`, `NY AM`, `LDN CLS`, `NY PM`, `SB LDN/NYAM/NYPM`, `MACRO`) | Shading background (`show_kz_bg`) + label di atas bar awal sesi (`show_kz_lbl`) | Menandai jendela Kill Zone aktif; Silver Bullet (`03-04`, `10-11`, `14-15 NY`) & ICT Macros (`09:50`, `10:50`, `13:50`, `15:15 NY`) tampil lewat shading & teks panel `LDN SB` / `NY AM SB` / `NY PM SB` / `ICT MACRO` / `+ MAC`. |
| `LUNCH` (`NY LUNCH`) / `ROLLOVER` | Status panel & header (`12:00–13:30 NY` & `16:00–18:00 NY`) | Zona larangan entri baru (`AVOID (NY LUNCH)` dan `AVOID (ROLLOVER)`). |

---

### A.7 Live Panel & Backtest Dashboard Rows

#### 1. Panel `COMPASS v3` (`01_compass`, 2 kolom × 9 baris)

| Baris | Kolom Kiri | Isi Kolom Kanan & Variasi Nilai |
| :---: | :--- | :--- |
| **0** | `COMPASS v3` | Status utama: `TRADE OK`, `TRADE (CAUTION)`, `AVOID TODAY`, `AVOID (NY LUNCH)`, `AVOID (ROLLOVER)`, `HTF VIEW`, `HTF (CAUTION)`, `WAIT KZ`. |
| **1** | `Daily Filter` | `CLEAN`, `AVOID: NEWS (MANUAL)`, `AVOID: S&D (PDH+PDL)`, `AVOID: S&D (ASIA H+L)`, `AVOID: ADR >= <X>%`, `AVOID: FRI >= <H>:00 NY`, `CAUTION: S&D ...`, `CAUTION: ADR ...`, `CAUTION: POST-EXP (<X>%)`, `CAUTION: PREV INSIDE DAY`, `CAUTION: KONFLIK D/4H`, `CAUTION: 1H BEDA ARAH`. |
| **2** | `Kill Zone` | `ASIA KZ`, `LONDON KZ` / `LDN KZ + SB`, `NY AM KZ` / `NY AM + SB`, `LDN CLOSE` / `LDN CLS + SB`, `NY PM KZ` / `NY PM + SB`, `LDN SB`, `NY AM SB`, `NY PM SB`, `ICT MACRO` (plus sufiks ` + MAC`), `NY LUNCH`, `ROLLOVER`, `OUTSIDE KZ`, `TF > 1H`, `TF > 4H`. |
| **3** | `ADR (<adr_len>D)` | `<pct>% (<today_rng>/<d_adr>)` — hijau jika normal, kuning saat mendekati/CAUTION, merah saat `AVOID`. |
| **4** | `PO3 (TDO)` | `BELOW TDO (Disc) ✓` / `(vs D)`, `ABOVE TDO (Prem) ✓` / `(vs D)`, `AT TDO`, atau `-`. |
| **5** | `HTF Bias` | `D:<▲/▼/—> 4H:<▲/▼/—> 1H:<▲/▼/—>` dengan tag `✓`, `[D≠4H]`, atau `[4H≠1H]`. |
| **6** | `Seek & Dest` | `CLEAN (0/2)`, `1 Sisi Swept (OK)`, `Asia Kecil (<X%)`, `S&D 2 SISI (AVOID/CAUT/OFF)`. |
| **7** | `ERL Atas` | Level ERL terdekat di atas `close` (`<Tag> @ <Harga>`) atau `All Swept`. |
| **8** | `ERL Bawah` | Level ERL terdekat di bawah `close` (`<Tag> @ <Harga>`) atau `All Swept`. |

#### 2. Panel Checklist Live `TRIGGER v6.5` (`IS`) & `MTF TRIG v1.0` (`IM`) (`2 × 13` baris)

| Baris | `IS` (`TRIGGER v6.5`) | `IM` (`MTF TRIG v1.0`) |
| :---: | :--- | :--- |
| **0** | `TRIGGER v6.5 (Min <S/A/B/C>)` \| `<plan.status>` / `2. WAIT MSS (BUY/SELL)` / `CEK DISPLACE (ANTI-RUN)` / `STANDBY` / `TF > <max_ltf> (TURUNKAN)` | `MTF TRIG v1.0 [<tf>]` \| `<plan.status>` / `WAIT MSS (MTF)` / `CEK DISPLACE` / `STANDBY` / `TF > M15 (!)` |
| **1** | `Filter Arah` \| `BUY/SELL (<bias_align>)` / `MIXED` / `Manual` / `BOTH` | `HTF Bias` \| `BUY/SELL (<bias_tag>)` / `MIXED` / `Manual` / `BOTH` |
| **2** | `1. Sweep / IRL` \| `✓ <sw_tag>` / `… Cek Displace` / `○ Wait` (atau `Aturan LTF` jika TF invalid) | `MTF Engine` \| `<M15>M5>M3> \| LTF 1m: <XX>%` (peringatan warna bila `< ltf_min_sync_warn`) |
| **3** | `2. MSS (<tf>)` \| `✓ Confirmed (<tf>)` / `⚡ EARLY ...` / `○ Tunggu MSS` | `1. Sweep / IRL` \| `✓ <sw_tag> (<src> <tf>)` / `○ Wait` |
| **4** | `3. Narasi` \| `✓ <ERL->IRL> (<irl_tf>)` / `✗ Tidak Ada` | `2. MSS (MTF)` \| `✓ MSS <badge>` / `⚡ EARLY ...` / `○ Wait MSS (<mtf_act>)` |
| **5** | `4. tCISD / iFVG` \| `✓ tCISD` / `iFVG` / `tCISD+iFVG` / `✗ MSS Only` | `3. Narasi & DOL` \| `✓ <narr> → <dol_tag>` / `- (<dol_tag>)` |
| **6** | `5. SMT` \| `✓ <smt>` / `… <PROX>` / `✗ Tidak Ada` / `OFF` | `4. tCISD / iFVG` \| `✓ tCISD` / `iFVG` / `tCISD+iFVG` / `✗ MSS Only` |
| **7** | `DOL Target` \| `<dol_tag> @ <px>` / `StdDev Only` (+ `⚠ DOL Obs`) | `5. SMT Sync` \| `✓ <smt> (<XX>%)` / `Sync <tf>: <XX>%` / `OFF` |
| **8** | *(Merged)* `▲ BUY \| RANK S (5/5)` atau `Est. RANK ...` | `Quarter (SSMT)` \| `Q<n> (<siklus>) \| H:<px> L:<px>` |
| **9** | `ENTRY` \| `<px> (<ent_src>)` | *(Merged)* `▲ BUY [S 5/5] [M15←M1]` atau `WAIT MSS -> Trigger Armed` |
| **10** | `SL` / `SL (BE)` \| `<px>` | `ENTRY` \| `<px> [<mss_tf> <ent_src>]` (atau `-`) |
| **11** | `<t1_tag>` \| `<tp1> (1:<rr1>)` | `SL` / `SL (BE)` \| `<px>` (atau `-`) |
| **12** | `<t2_tag>` \| `<tp2> (1:<rr2>)` | `TP1 / TP2` \| `<tp1> (<rr1>R) \| <tp2> (<rr2>R)` (atau `-`) |

#### 3. Dashboard Backtest `BT STRAT v3.3` (`SS`: `3×18`) & `MTF BT v1.1` (`SM`: `3×22`)

| Baris | Kolom 0 (Label) | Kolom 1 (Metrik Tengah) | Kolom 2 (Metrik Kanan) |
| :---: | :--- | :--- | :--- |
| **0** | `BT STRAT v3.3 [<tf> \| <win>]` (`SS`) / `MTF BT v1.1 [<tf> \| <win>]` (`SM`) | *(digabung dgn col 0)* | Status aktif: `FLAT (<last_sig>)`, status trade, atau `! Raise Calc Bars` |
| **1** | `Net R / Avg / PF` | `<net_r>R (<avg_r>)` | `PF <pf_val>` |
| **2** | `Win% (TP1+ / TP2)` | `<wr_tp1>% / <wr_tp2>%` | `<n_tp2>W <n_be>BE <n_sl>L` |
| **3** | `Signals / Fill` | `<n_sig> / <n_fill> (<fill_pct>%)` (`SM` kurangi `n_upgraded` dari penyebut) | `M:<missed> E:<expired> I:<inval>` (`SM` tambah `U:<upgraded>`) |
| **4** | `Max DD / Loss Strk` | `-<max_dd_r>R` | `Max <max_loss_streak> Loss` |
| **5** | `BREAKDOWN` | `Trades (TP1+ WR)` | `Net R` |
| **6..9** | `Rank S`, `Rank A`, `Rank B`, `Rank C` | `<cnt> (<wins>W <wr>%)` | `<net>R` |
| **10..13** | `SMT: SS ✓`, `SMT: SMT BRK`, `SMT: MANIP/SMT`, `SMT: No SMT` | `<cnt> (<wins>W <wr>%)` | `<net>R` |
| **14..16** | `Sess: ASIA`, `Sess: LDN`, `Sess: NY` | `<cnt> (<wins>W <wr>%)` | `<net>R` |
| **17** (`SS`) | `Bias: <bias_short>` | `SMT <tf>: <XX>%` (`0% BLIND` / `SMT: OFF`) | `Cost: ON` / `Cost: 0 !` / `IRL:<tf>` |
| **17..20** (`SM`) | `MSS: M15`, `MSS: M5`, `MSS: M3`, `Swp: LTF/FB` | `<cnt> (<wins>W <wr>%)` atau `OFF (>M5/>M3)` | `<net>R` atau `-` |
| **21** (`SM`) | `Bias: <bias_short>` (`! 4H ONLY` merah jika `4H Only`) | `SMT <tf>: <XX>%` (`0% BLIND` / `SMT: OFF`) | `LTF 1m: <XX>% \| Cost: ON` / `Cost: 0 !` / `IRL:<tf>` |

---

## Bagian B — Referensi Lengkap 217 Input Settings

### B.0 `01_compass` — Semua 64 Input (Urutan TradingView Settings)

#### Group 1 — `1. Daily AVOID Filter (Proteksi Akun Funded)`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mode Red Folder News (Kunci AVOID: CPI / NFP / FOMC) | `manual_news_avd` | `Comp`, `SS`, `SM` | `false` | `bool` | Mengunci status harian menjadi `AVOID: NEWS (MANUAL)` sehingga Gatekeeper memblokir entri baru. |
| Periode Rata-Rata ADR (Hari) | `adr_len` | `Comp`, `IS`, `IM`, `SS`, `SM` | `14` | `3..30` | Jumlah hari *lookback* untuk menghitung *Average Daily Range* (`d_adr`) untuk filter ADR (`Comp`/`SS`/`SM`) dan `cap_tp_adr` (`IS`/`IM`/`SS`/`SM`). |
| Ambang ADR Exhausted (%) | `adr_avoid_pct` | `Comp`, `SS`, `SM` | `85.0` / `85.0` / `100.0` | `50.0..150.0` (`step 5.0`) | Ambang `%` rentang hari ini terhadap `ADR` sebelum memicu `AVOID` atau `CAUTION`. |
| Mode Filter ADR Exhausted | `adr_mode` | `Comp`, `SS`, `SM` | `"AVOID"` / `"AVOID"` / `"CAUTION"` | `["AVOID", "CAUTION", "Off"]` | Menentukan apakah tembus `adr_avoid_pct` menghentikan trading (`AVOID`), memberi peringatan (`CAUTION`), atau dimatikan. |
| Mode S&D Prev Day (Sweep PDH + PDL) | `sd_pd_mode` | `Comp`, `SS`, `SM` | `"AVOID"` | `["AVOID", "CAUTION", "Off"]` | Tindakan saat hari ini sudah menyapu kedua sisi `PDH` dan `PDL` (*Seek & Destroy* harian). |
| Mode S&D Asia (Sweep Asia H + Asia L) | `sd_asia_mode` | `Comp`, `SS`, `SM` | `"CAUTION"` | `["AVOID", "CAUTION", "Off"]` | Tindakan setelah sesi Asia selesai dan kedua sisi `Asia H` & `Asia L` sudah tersapu di hari trading yang sama. |
| Min Range Asia untuk S&D (% ADR) | `sd_asia_min_adr` | `Comp`, `SS`, `SM` | `15.0` / `15.0` / `20.0` | `0.0..60.0` (`step 2.5`) | Lebar minimum sesi Asia (`% ADR`) agar sapuan 2-sisi Asia dianggap *Seek & Destroy* (range Asia terlalu sempit diabaikan). |
| AVOID Jumat Sore | `avoid_fri_pm` | `Comp`, `SS`, `SM` | `true` | `bool` | Mengaktifkan pemblokiran `AVOID` setiap hari Jumat mulai jam `fri_pm_hour`. |
| Jam Mulai AVOID Jumat Sore (NY) | `fri_pm_hour` | `Comp`, `SS`, `SM` | `11` / `11` / `12` | `8..16` (jam NY) | Jam New York mulai aktifnya blokir Jumat sore (`11:00` untuk XAU, `12:00` untuk NQ). |
| Peringatan CAUTION jika Kemarin Ekspansi (> Ambang ADR) | `warn_post_exp` | `Comp` | `true` | `bool` | Menampilkan `CAUTION: POST-EXP` di panel `Compass` bila rentang hari kemarin melebihi `post_exp_pct`. |
| Ambang Ekspansi Kemarin (% ADR) | `post_exp_pct` | `Comp` | `150.0` | `110.0..250.0` (`step 10.0`) | Ambang `% ADR` hari kemarin untuk memicu peringatan hari pasca-ekspansi (*consolidation risk*). |

#### Group 2 — `2. Kill Zones, Silver Bullet & ICT Macros (Waktu New York)`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tampilkan Shading Background Kill Zone | `show_kz_bg` | `Comp` | `true` | `bool` | Menggambar *background tint* transparan pada jendela Kill Zone, Silver Bullet, dan ICT Macro yang aktif. |
| Tandai Label Awal Kill Zone di Chart | `show_kz_lbl` | `Comp` | `true` | `bool` | Menggambar label teks (`ASIA KZ`, `LDN KZ`, `NY AM`, `LDN CLS`, `NY PM`) di atas bar pembuka tiap sesi. |
| Aktifkan Asia Kill Zone | `en_asia_kz` | Semua (`Comp`, `IS`, `IM`, `SS`, `SM`) | `true` / `true` / `false` | `bool` | Mengaktifkan jendela waktu Asia KZ (`Comp` hanya shading/status; `IS`/`IM` tandai `KZ✓`; `SS`/`SM` izinkan entri bila Gatekeeper aktif). |
| Jam Asia KZ (NY) | `sess_asia` | Semua | `"2000-0000"` | `session` | Rentang jam New York untuk Asia Kill Zone dan pelacakan `Asia H/L`. |
| Aktifkan London Kill Zone | `en_ldn_kz` | Semua | `true` | `bool` | Mengaktifkan jendela London KZ. |
| Jam London KZ (NY) | `sess_ldn` | Semua | `"0200-0500"` | `session` | Rentang jam New York untuk London KZ dan pelacakan `LDN H/L`. |
| Aktifkan NY AM Kill Zone | `en_ny_kz` | Semua | `true` | `bool` | Mengaktifkan jendela NY AM KZ. |
| Jam NY AM KZ (NY) | `sess_ny` | Semua | `"0700-1000"` / `"0700-1000"` / `"0830-1100"` | `session` | Rentang jam New York untuk NY AM KZ dan pelacakan `NY H/L`. |
| Aktifkan London Close KZ | `en_ldnc_kz` | Semua | `true` / `true` / `false` | `bool` | Mengaktifkan jendela London Close KZ. |
| Jam London Close KZ (NY) | `sess_ldnc` | Semua | `"1000-1200"` | `session` | Rentang jam New York untuk London Close KZ (`LDNC`). |
| Aktifkan NY PM Kill Zone (Index 13:30-16:00 NY) | `en_nypm_kz` | Semua | `false` / `false` / `true` | `bool` | Mengaktifkan jendela NY PM KZ serta pelacakan `NY PM H/L` sebagai ERL aktif. |
| Jam NY PM KZ (NY) | `sess_nypm` | Semua | `"1330-1600"` | `session` | Rentang jam New York untuk NY PM KZ. |
| Deteksi Silver Bullet (03-04, 10-11, 14-15 NY) | `en_sb` | Semua | `true` | `bool` | Mengaktifkan deteksi jendela *Silver Bullet* (`03:00–04:00`, `10:00–11:00`, `14:00–15:00 NY`). |
| Cakupan Silver Bullet | `sb_scope` | Semua | `"Ikuti KZ Aktif"` | `["Ikuti KZ Aktif", "Semua 3 SB (03, 10, 14 NY)"]` | `Ikuti KZ Aktif`: SB hanya aktif jika sesi induknya (`LDN`/`NY`/`LDNC`/`NYPM`) aktif; `Semua 3 SB`: aktifkan ketiganya independen. |
| Deteksi ICT Macros (09:50, 10:50, 13:50, 15:15 NY) | `en_macros` | Semua | `false` / `false` / `true` | `bool` | Mengaktifkan 4 jendela algoritma makro NY (`09:50–10:10`, `10:50–11:10`, `13:50–14:10`, `15:15–15:45 NY`). |

#### Group 3 — `3. External Liquidity (ERL), Session Open & PO3`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Active Only (Hapus Garis ERL Jika Sudah Tersapu) | `active_only` | `Comp` | `true` | `bool` | Jika `true`, garis ERL yang sudah tersapu dihapus; jika `false`, berubah menjadi garis *dotted* redup bertag `x <ERL>`. |
| Tampilkan True Day Open (TDO 00:00 NY) | `show_tdo` | `Comp` | `true` | `bool` | Menampilkan garis `TDO` (`00:00 NY`) untuk referensi *Premium/Discount* PO3. |
| Tampilkan 08:20 NY Open (COMEX Gold) | `show_open_0820` | `Comp` | `true` / `true` / `false` | `bool` | Menampilkan garis `08:20 O` (pembukaan COMEX Gold; hanya pada TF `<= 10m`). |
| Tampilkan 08:30 NY Open (US Macro / News) | `show_open_0830` | `Comp` | `true` | `bool` | Menampilkan garis `08:30 O` (rilis berita makro AS; TF `<= 30m`). |
| Tampilkan 09:30 NY Open (Equity Cash Open) | `show_open_0930` | `Comp` | `false` / `false` / `true` | `bool` | Menampilkan garis `09:30 O` (pembukaan saham/indeks AS; TF `<= 30m`). |
| Tampilkan NWOG (Weekly Open) & NDOG (Daily Open) | `show_nwog_ndog` | `Comp` | `false` / `false` / `true` | `bool` | Menampilkan level gap pembukaan mingguan (`NWOG`) dan harian (`NDOG`). |
| Tampilkan PWH / PWL (Prev Week) | `show_pw` | `Comp` | `true` | `bool` | Menampilkan garis *Previous Week High / Low*. |
| Tampilkan PDH / PDL (Prev Day) | `show_pd` | `Comp` | `true` | `bool` | Menampilkan garis *Previous Day High / Low*. |
| Tampilkan Asia High / Low | `show_asia_hl` | `Comp` | `true` | `bool` | Menampilkan garis `Asia H` / `Asia L` setelah sesi Asia tutup. |
| Tampilkan London High / Low | `show_ldn_hl` | `Comp` | `true` | `bool` | Menampilkan garis `LDN H` / `LDN L` setelah sesi London tutup. |
| Tampilkan NY AM High / Low | `show_ny_hl` | `Comp` | `true` | `bool` | Menampilkan garis `NY H` / `NY L` setelah sesi NY AM tutup. |
| Tampilkan NY PM High / Low | `show_nypm_hl` | `Comp` | `false` / `false` / `true` | `bool` | Menampilkan garis `NY PM H` / `NY PM L` setelah sesi NY PM tutup. |
| Tampilkan Prev RTH High / Low (09:30-16:00 NY) | `show_prev_rth` | `Comp` | `false` / `false` / `true` | `bool` | Menampilkan garis `RTH H` / `RTH L` sesi reguler ekuitas AS hari sebelumnya. |
| Jarak Label ERL ke Kanan (Bar, Anti-Tumpuk Indikator 2) | `ext_erl_base` | `Comp` | `48` | `4..120` | Offset horizontal dasar label `Compass` di kanan candle terakhir (lane `48+` agar tidak menabrak label `Trigger` di lane `6..40`). |
| Auto Geser Kanan Anti-Tumpuk Label ERL | `auto_stagger` | `Comp`, `IS` | `true` | `bool` | Menggeser label ke kanan otomatis bila dua level harga berdekatan (`<= 0.45 × ATR`) agar teks tidak bertumpuk. |
| Jarak Geser Anti-Tumpuk (Bar) | `stagger_step` | `Comp`, `IS` | `7` (`IS`: `6`) | `3..25` (`IS`: `3..20`) | Langkah geser (bar) tiap kali terjadi tabrakan label vertikal. |

#### Group 4 — `4. Tampilan Visual (Garis 1px & Font 10)`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Comp` / `IS` / `IM` / `SS` / `SM`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tampilkan Panel Funded Compass | `show_panel` | `Comp`, `IS`, `IM` | `true` | `bool` | Menampilkan/menyembunyikan tabel status (`COMPASS v3` / `TRIGGER v6.5` / `MTF TRIG v1.0`). |
| Posisi Panel | `tbl_pos_in` | `Comp`, `IS`, `IM` | `"Top Right"` (`IS`/`IM`: `"Bottom Right"`) | `["Top Right", "Top Left", "Bottom Right", "Bottom Left"]` | Posisi sudut tabel di chart agar panel Slot 1 & Slot 2 tidak saling menimpa. |
| Ukuran Font | `font_sz` | Semua | `10` (`IM`/`SS`/`SM`: `9`) | `7..16` (`IM`/`SS`/`SM`: `7..14`) | Ukuran font seluruh label chart dan sel tabel. |
| Warna OK / Bullish | `col_bull` | `Comp`, `IS`, `IM` | `#089981` | `color` | Warna status OK, sinyal bullish, HTF IRL+, dan TP. |
| Warna AVOID / Bearish | `col_bear` | `Comp`, `IS`, `IM` | `#f23645` | `color` | Warna status AVOID, sinyal bearish, HTF IRL-, dan SL. |
| Warna Caution / Wait | `col_warn` | `Comp`, `IS`, `IM` | `#ffb300` (`IS`/`IM`: `#c67c00`) | `color` | Warna peringatan CAUTION, `[CB]` counter-bias, dan `PROX` SMT. |
| Warna Garis TDO (PO3) | `col_tdo` | `Comp` | `#b2b5be` | `color` | Warna garis `TDO`. |
| Warna Garis 08:20 / 08:30 / 09:30 Open | `col_open` | `Comp` | `#ffd54f` | `color` | Warna garis anchor jam buka NY. |
| Warna Garis NWOG / NDOG | `col_gap` | `Comp` | `#9575cd` | `color` | Warna garis `NWOG` dan `NDOG`. |
| Warna Garis PWH / PWL | `col_pw` | `Comp` | `#ab47bc` | `color` | Warna garis `PWH` dan `PWL`. |
| Warna Garis PDH / PDL | `col_pd` | `Comp` | `#2962ff` | `color` | Warna garis `PDH` dan `PDL`. |
| Warna Asia KZ & H/L | `col_asia` | `Comp` | `#26c6da` | `color` | Warna shading, label, dan H/L Asia. |
| Warna London KZ & H/L | `col_ldn` | `Comp` | `#42a5f5` | `color` | Warna shading, label, dan H/L London. |
| Warna NY AM KZ & H/L | `col_ny` | `Comp` | `#ff9800` | `color` | Warna shading, label, dan H/L NY AM. |
| Warna London Close KZ | `col_ldnc` | `Comp` | `#ec407a` | `color` | Warna shading dan label London Close. |
| Warna NY PM KZ & H/L | `col_nypm` | `Comp` | `#ab47bc` | `color` | Warna shading, label, dan H/L NY PM. |
| Warna Prev RTH H/L | `col_rth` | `Comp` | `#66bb6a` | `color` | Warna garis `RTH H` dan `RTH L`. |
| Warna ICT Macro Highlight | `col_macro` | `Comp` | `#00bcd4` | `color` | Warna shading jendela ICT Macro. |
| Warna Neutral / Swept | `col_neut` | `Comp`, `IS`, `IM` | `#787b86` (`IS`/`IM`: `#606570`) | `color` | Warna garis tersapu, status netral, dan item invalid/nonaktif. |
| Background Panel | `col_bg` | `Comp`, `IS`, `IM` | `color.new(#131722, 12)` | `color` | Warna latar belakang sel tabel. |
| Background Header | `col_hdr` | `Comp`, `IS`, `IM` | `color.new(#1e222d, 5)` | `color` | Warna latar belakang baris judul tabel. |
| Warna Border | `col_brd` | `Comp`, `IS`, `IM` | `color.new(#363a45, 30)` | `color` | Warna bingkai dan garis pemisah tabel. |

---

### B.1 Group 0 — Gatekeeper (`SS`/`SM`), Kill Zones & Session ERL (`IS`/`IM`/`SS`/`SM`)

> Pada **`IS`/`IM`**, seluruh filter Gatekeeper sudah dihapus (`0. Kill Zones & Session ERL` hanya berisi `en_asia_kz` s.d. `use_prev_rth_erl`). Opsi `gate_mode` dan `manual_news_avd`..`fri_pm_hour` hanya ada di **`SS`/`SM`** (selain `Comp`).

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mode Gatekeeper | `gate_mode` | `SS`, `SM` | `"Hard Block (Stop Signal)"` | `["Hard Block (Stop Signal)", "Soft Warning (Tandai Saja)", "Off (Backtest / Bebas)"]` | `Hard Block`: menghentikan deteksi/sinyal baru saat `AVOID`/luar KZ/Lunch/Rollover; `Soft Warning`: tetap eksekusi sambil menandai; `Off`: abaikan Gatekeeper penuh. |
| Lacak Prev RTH H/L (09:30-16:00 NY) sebagai ERL | `use_prev_rth_erl` | `IS`, `IM`, `SS`, `SM` | `false` / `false` / `true` | `bool` | Menambahkan `RTH H/L` (`09:30–16:00 NY`) ke mesin deteksi *sweep* ERL dan target DOL. |

*(Variabel lain di Group 0 `SS`/`SM` & `IS`/`IM`: `manual_news_avd`, `adr_len`, `adr_mode`, `adr_avoid_pct`, `sd_pd_mode`, `sd_asia_mode`, `sd_asia_min_adr`, `avoid_fri_pm`, `fri_pm_hour`, `en_asia_kz`, `sess_asia`, `en_ldn_kz`, `sess_ldn`, `en_ny_kz`, `sess_ny`, `en_ldnc_kz`, `sess_ldnc`, `en_nypm_kz`, `sess_nypm`, `en_sb`, `sb_scope`, `en_macros` — lihat detail persisnya pada Group 1 & Group 2 di [B.0](#b0-01_compass--semua-64-input-urutan-tradingview-settings)).*

---

### B.2 Group 1 — `1. Aturan Baku, Bias Alignment & Filter Rank`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Minimal Rank Setup Ditampilkan / Dieksekusi | `min_rank_in` | `IS`, `IM`, `SS`, `SM` | `"A (Min 4/5)"` | `["S (Full 5/5)", "A (Min 4/5)", "B (Min 3/5)", "C (Semua Trigger + MSS)"]` | Ambang skor minimum dari 5 pilar agar proposal setup ditampilkan atau dieksekusi. |
| Maksimal Timeframe LTF (Wajib MSS) | `max_ltf_in` | `IS`, `SS`, `SM` | `"M30"` | `["M30", "M15", "M5"]` | Pada `IS`/`SS`: TF chart di atas batas ini menghentikan kalkulasi sinyal dan menampilkan peringatan di panel. Pada `SM`: legacy input (engine MTF otomatis membatasi chart `<= M15`). |
| Filter Arah Setup | `dir_mode` | `IS`, `IM`, `SS`, `SM` | `"Auto (Ikuti HTF Bias)"` | `["Auto (Ikuti HTF Bias)", "Manual: BUY Only", "Manual: SELL Only", "Both (Semua Arah)"]` | Mengunci arah setup yang diizinkan mengikuti bias HTF, manual satu arah, atau bebas dua arah. |
| Mode Alignment Bias HTF | `bias_align_mode` | `IS`, `IM`, `SS`, `SM` | `"4H + 1H Aligned"` | `["1H Only", "4H Only", "4H + 1H Aligned", "D + 4H Aligned", "D + 4H + 1H Aligned", "Custom TF"]` | Menentukan kombinasi *timeframe* struktur HTF yang harus searah sebelum bias aktif (`4H + 1H Aligned` adalah preset terkunci XAUUSD & NASDAQ). |
| Timeframe Custom Bias (Mode Custom TF) | `htf_bias_tf` | `IS`, `IM`, `SS`, `SM` | `"60"` | `timeframe` | Timeframe HTF yang dipakai ketika `bias_align_mode = "Custom TF"`. |
| Sembunyikan Garis SMT Berlawanan Arah | `hide_counter_smt` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Menyembunyikan garis & label SMT di chart yang arahnya berlawanan dengan `allow_bull` / `allow_bear`. |

---

### B.3 Group 2 — `2. HTF IRL (Gap / FVG Minimal H1) & IRL Tap`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Timeframe HTF IRL (M15 / H1 / 4H / D) | `irl_tf_in` | `IS`, `IM`, `SS`, `SM` | `"H1"` | `["M15", "H1", "4H", "Daily"]` | Timeframe FVG eksternal/internal yang dilacak non-repainting sebagai zona HTF IRL & target `DOL`. |
| Tampilkan Zona HTF IRL Terdekat (1 Bull + 1 Bear) | `show_htf_irl` | `IS`, `IM` | `true` | `bool` | Menggambar kotak `IRL <TF> (+)` dan `IRL <TF> (-)` terdekat yang belum ter-mitigasi (tetap tampil di `M30`/`H1` selama chart TF `<= irl_tf_in`). |
| Tampilkan Zona HTF iFVG Terdekat (Inversi IRL) | `show_htf_ifvg` | `IS`, `IM` | `true` | `bool` | Menggambar kotak *dashed* `iFVG <TF> (+)/(-)` terbaru hasil inversi FVG HTF beserta tag bias `[4H+1H ✓]` / `[CB 4H+1H]` / `[MIX]` (tetap tampil di `M30`/`H1` selama chart TF `<= irl_tf_in`). |
| Aktifkan Trigger IRL Tap + Displace -> MSS (Tanpa Sweep) | `enable_irl_tap` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengizinkan sentuhan zona HTF IRL + *displacement* memicu `PendingSetup` menuju MSS tanpa perlu *sweep* level likuiditas. |
| IRL Tap (Tanpa Sweep) Maksimal Rank A (Rank S Wajib Sweep) | `cap_irl_tap_a` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Membatasi skor setup berbasis `IRL Tap` maksimal `4/5` (Rank A) agar Rank S selalu eksklusif untuk setup berbasis *Sweep*. |
| Jarak Label HTF IRL ke Kanan (Bar) | `ext_irl` | `IS`, `IM` | `16` | `2..40` | Perpanjangan kotak & posisi label zona HTF IRL ke kanan candle terakhir. |

---

### B.4 Group 3 — `3. Garis Likuiditas Aktif, Turtle Soup & Anti-Run`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Panjang Pivot Internal Liquidity (Bar) | `sw_len` | `IS`, `IM`, `SS`, `SM` | `5` | `2..20` | Jumlah bar kiri & kanan (`ta.pivothigh/low`) untuk mendeteksi titik `Int BSL` dan `Int SSL`. |
| Jumlah Garis Internal Liquidity Aktif per Sisi | `max_int_liq` | `IS`, `IM`, `SS`, `SM` | `2` | `1..4` | Kapasitas antrean ring-buffer level internal liquidity yang dilacak per sisi (`Bull`/`Bear`). |
| Tandai Garis Internal Liquidity (Int SSL / Int BSL) | `show_int_liq` | `IS`, `IM` | `true` | `bool` | Menggambar garis & label `Int SSL` / `Int BSL` aktif di kanan chart. |
| Gaya Garis Internal Liquidity | `sty_int_liq` | `IS` | `"Dotted"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `Int SSL` / `Int BSL`. |
| Jarak Label Internal Liquidity (Bar) | `ext_int_liq` | `IS` | `6` | `2..40` | Offset horizontal dasar label `Int SSL` / `Int BSL` di kanan chart. |
| Tandai Garis Major Swing ERL (ERL Sw H / L) | `show_erl_sw` | `IS`, `IM` | `true` | `bool` | Menggambar garis & label `ERL Sw H` / `ERL Sw L` aktif di kanan chart. |
| Gaya Garis Major Swing ERL | `sty_erl_sw` | `IS` | `"Dashed"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `ERL Sw H` / `ERL Sw L`. |
| Jarak Label Major Swing ERL (Bar) | `ext_erl_sw` | `IS` | `12` | `2..40` | Offset horizontal dasar label `ERL Sw H` / `ERL Sw L`. |
| Tandai Garis & Label Sweep Valid / IRL Tap | `show_swp_line` | `IS` | `true` | `bool` | Menampilkan garis & label historis `TS`, `TS-2B`, `Swp+Disp`, `IRL Tap` saat tervalidasi. |
| Tandai Garis & Label Sweep Valid / IRL Tap | `show_swp_lbl` | `IM`, `SS`, `SM` | `true` | `bool` | Padanan `show_swp_line` pada `IM`, `SS`, dan `SM` untuk menampilkan garis & label sweep/IRL Tap. |
| Gaya Garis Sweep Valid | `sty_swp` | `IS` | `"Dashed"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis horizontal penanda level *sweep*/*IRL Tap*. |
| Anotasi Sweep Lawan Bias HTF (Visual Saja) | `counter_swp_mode` | `IS`, `IM` | `"ERL / Sesi Saja"` | `["Off (Bias Saja)", "ERL / Sesi Saja", "Semua (ERL + Internal)"]` | Menggambar sapuan berlawanan bias HTF bertag `[CB]` berwarna `col_warn` murni untuk konteks visual tanpa menghasilkan sinyal. |
| Turtle Soup Wajib Langsung Displace | `req_disp_on_ts` | `IS`, `IM`, `SS`, `SM` | `false` | `bool` | Jika `true`, `TS` / `TS-2B` tetap mewajibkan *displacement/FVG/tCISD* pada bar *reclaim* agar valid. |
| Maks Bar Reclaim + Displace (Filter Anti-Run) | `max_reclaim_bars` | `IS`, `IM`, `SS`, `SM` | `3` | `1..8` | Batas bar maksimum sejak level tertembus untuk *reclaim* dan *displace* sebelum kandidat dibatalkan. |
| Smooth ATR Anti-09:30 NY (max(ATR14, 0.8*ATR50)) | `use_smooth_atr` | `IS`, `IM`, `SS`, `SM` | `false` / `false` / `true` | `bool` | Meredam distorsi `ATR(14)` akibat lonjakan candle open `09:30 NY` dengan batas bawah `0.8 × ATR(50)`. |
| Kekuatan Body Displacement (x ATR) | `disp_atr_mult` | `IS`, `IM`, `SS`, `SM` | `0.65` / `0.65` / `0.7` | `0.2..2.5` (`step 0.05`) | Ukuran body candle minimum (`abs(close - open) >= disp_atr_mult × ATR`) agar dianggap *displacement*. |
| Batas Close Tembus Dianggap RUN (x ATR) | `run_atr_max` | `IS`, `IM`, `SS`, `SM` | `1.2` / `1.2` / `1.35` | `0.3..4.0` (`step 0.1`) | Batas jarak penembusan *close* di luar level sebelum sapuan diklasifikasikan sebagai *breakout/RUN* dan kandidat dibatalkan. |

---

### B.5 Group 4 — `4. MSS (LTF), FVG / tCISD / iFVG, Entry, SL & Lifecycle`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Pivot MSS Kiri (Bar) | `mss_left` | `IS`, `IM`, `SS`, `SM` | `3` | `1..15` | Jumlah bar kiri untuk deteksi *swing pivot* LTF yang menjadi level tembus MSS. |
| Pivot MSS Kanan (Bar) | `mss_right` | `IS`, `IM`, `SS`, `SM` | `2` | `1..10` | Jumlah bar kanan konfirmasi pivot MSS (non-repainting setelah pivot terbentuk). |
| Maks Bar Menunggu MSS Setelah Sweep / IRL Tap | `max_wait_mss` | `IS`, `IM`, `SS`, `SM` | `18` | `3..60` | Batas umur `PendingSetup` menunggu break MSS sebelum kedaluwarsa. |
| Wajib Displacement/FVG saat Break MSS | `req_mss_disp` | `IS`, `IM`, `SS`, `SM` | `false` | `bool` | Jika `true`, candle pemecah MSS wajib memiliki *displacement body* atau mencetak FVG baru. |
| Maks Usia FVG LTF untuk iFVG (Bar) | `fvg_lookback` | `IS`, `IM`, `SS`, `SM` | `12` | `3..40` | Umur maksimum FVG LTF lawan arah agar masih sah diinversi menjadi `iFVG`. |
| Ukuran Min FVG Valid (x ATR) | `min_fvg_atr` | `IS`, `IM`, `SS`, `SM` | `0.15` | `0.0..1.0` (`step 0.05`) | Lebar minimum gap FVG (`× ATR`) agar dihitung untuk konfluensi entry & `iFVG`. |
| Tampilkan Garis & Label tCISD / iFVG di Chart | `show_conf_vis` | `IS` | `true` | `bool` | Menggambar garis & label `tCISD` dan `iFVG` saat terkonfirmasi. |
| Tampilkan Garis & Label tCISD / iFVG di Chart | `show_conf_lbl` | `IM`, `SS`, `SM` | `true` | `bool` | Padanan `show_conf_vis` pada `IM`, `SS`, dan `SM`. |
| Tampilkan Garis & Label MSS di Chart | `show_mss_vis` | `IS` | `true` | `bool` | Menggambar garis & label `MSS` di chart saat level struktur tertembus. |
| Tampilkan Garis & Label MSS di Chart | `show_mss_lbl` | `IM`, `SS`, `SM` | `true` | `bool` | Padanan `show_mss_vis` pada `IM`, `SS`, dan `SM`. |
| Model Titik ENTRY | `entry_type` | `IS`, `IM`, `SS`, `SM` | `"Limit (Retest PD Array)"` | `["Limit (Retest PD Array)", "Market (Close MSS)"]` | `Limit`: pasang limit order pada PD Array (`WAIT RETEST`); `Market`: langsung masuk di `close` bar MSS (`ACTIVE (MKT)`). |
| Prioritas Limit Entry | `entry_prio` | `IS`, `IM`, `SS`, `SM` | `"FVG Dulu (ICT 2022)"` | `["FVG Dulu (ICT 2022)", "tCISD / iFVG Dulu", "tCISD / iFVG Saja (Tanpa FVG)"]` | Urutan pemilihan harga *limit entry*: utamakan FVG (`FVG50`/`OTE`/`Outer Edge`), utamakan `tCISD`/`iFVG`, atau khusus `tCISD`/`iFVG` tanpa fallback FVG/EQ. |
| Level Retest FVG / OTE | `fvg_entry_lvl` | `IS`, `IM`, `SS`, `SM` | `"50% CE"` | `["Outer Edge", "50% CE", "OTE (0.65)"]` | Titik harga entry di dalam FVG (tepi luar, 50% tengah gap, atau retracement OTE 0.65). |
| Mode Buffer SL | `sl_buf_mode` | `IS`, `IM`, `SS`, `SM` | `"ATR Fraction"` / `"Points"` / `"ATR Fraction"` | `["ATR Fraction", "Points", "Ticks"]` | Satuan jarak tambahan di luar *swing extreme* SL (`Points` 0.5 terkunci untuk XAUUSD; `ATR Fraction` untuk NASDAQ). |
| Nilai Buffer SL | `sl_buf_val` | `IS`, `IM`, `SS`, `SM` | `0.15` / `0.5` / `0.12` | `0.0..500.0` (`step 0.05`) | Besaran buffer SL sesuai satuan `sl_buf_mode`. |
| Min Jarak SL (x ATR, 0 = Nonaktif) | `min_sl_atr` | `IS`, `IM`, `SS`, `SM` | `0.6` / `0.0` / `0.6` | `0.0..5.0` (`step 0.1`) | Batas minimum jarak SL terhadap `ATR` (`0.0` untuk Pure ICT Swing SL di XAUUSD; `0.6` di NASDAQ). |
| Aksi jika SL < Min ATR | `min_sl_action` | `IS`, `IM`, `SS`, `SM` | `"Perluas SL ke Min ATR"` / `"Skip Setup"` / `"Perluas SL ke Min ATR"` | `["Perluas SL ke Min ATR", "Skip Setup"]` | Tindakan saat jarak SL awal lebih kecil dari lantai minimum (`min_sl_atr` atau `min_sl_pct`): perlebar SL ke batas minimum atau batalkan setup (`Skip Setup`). |
| Max Jarak SL (x ATR, 0 = Nonaktif) | `max_sl_atr` | `IS`, `IM`, `SS`, `SM` | `3.5` | `0.0..15.0` (`step 0.25`) | Batas maksimum lebar SL terhadap `ATR` (`eff_max = max(max_sl_atr * ATR, min_sl_d)`); setup yang lebih lebar ditolak. |
| Mode Trigger True BE | `be_trigger_mode` | `IS`, `IM`, `SS`, `SM` | `"TP1 Hit (Partial + BE)"` | `["TP1 Hit (Partial + BE)", "1:1 R (Early BE)", "Off (Hold Full ke TP2)"]` | Menentukan kapan SL digeser ke Break-Even (`be_offset_atr`): saat hit TP1, saat mencapai 1:1R, atau tidak pernah BE. |
| Persentase Partial Close di TP1 (%) | `tp1_qty_pct` | `SS`, `SM` | `50` | `0..100` (`step 10`) | Persentase posisi yang ditutup saat `TP1` tercapai di *Strategy Tester* (`50%` = split 1+1 unit; `100%` = full exit di TP1). |
| Offset True BE saat Hit TP1 (x ATR) | `be_offset_atr` | `IS`, `IM`, `SS`, `SM` | `0.02` | `0.0..0.5` (`step 0.01`) | Jarak pengamanan profit kecil di atas/bawah harga entry (`× ATR`) saat SL pindah ke BE untuk menutup komisi. |
| Mode Early Entry (Sebelum MSS / V-Shape) | `early_mode` | `IS`, `IM` | `"iFVG + tCISD (Ketat)"` | `["Off (Wajib MSS)", "iFVG + tCISD (Ketat)", "iFVG Saja", "tCISD Saja"]` | Mengizinkan eksekusi sinyal V-shape *sebelum* swing MSS ditembus jika konfluensi PD Array sudah terpenuhi bersama *displacement*/*FVG*. |
| Early Entry Wajib di Dalam Kill Zone | `early_req_kz` | `IS`, `IM` | `true` | `bool` | Mewajibkan `in_kz_now = true` (Kill Zone / SB / Macro) agar `⚡EARLY` diizinkan terbit. |
| Early Entry Wajib Setelah IRL Tap / Sweep ERL | `early_req_poi` | `IS`, `IM` | `true` | `bool` | Mewajibkan adanya *POI* eksternal (`ERL` atau `HTF IRL`) sebelum sinyal `⚡EARLY` dapat terbit (mencegah early entry pada sapuan internal acak). |

---

### B.6 Group 5 (Ind) — `5. Proteksi Plan Aktif, Pembersihan & Lifecycle`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `Ind` / `Strat`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Lindungi Trade Aktif (FILLED / TP1 BE) dari Overwrite | `protect_active` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mencegah sinyal baru menimpa/menggantikan setup yang sudah berstatus `FILLED ✓`, `ACTIVE (MKT)`, `BE`, atau `TP1 HIT`. |
| Batal Limit saat Bias Berubah | `bias_inval_mode` | `IS`, `IM`, `SS`, `SM` | `"Mixed / Flip (Ketat)"` | `["Mixed / Flip (Ketat)", "Hard Flip Penuh", "HTF Induk Saja (4H Flip)", "Off (Tahan Setelah MSS)"]` | Aturan pembatalan limit `WAIT RETEST` (`INVALID (BIAS)`) jika bias HTF melemah/berbalik arah sebelum order terisi. |
| Batalkan Limit Order (WAIT RETEST) saat Lunch / Rollover | `sess_exp_limit` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Saklar utama pembatalan limit order `WAIT RETEST` saat memasuki jendela waktu terlarang (`EXPIRED (SESS)`). |
| Cakupan Batal Sesi Limit | `sess_exp_scope` | `IS`, `IM`, `SS`, `SM` | `"Lunch + Rollover"` | `["Lunch + Rollover", "Rollover Saja (Lewati Lunch)", "Off (Hold Antar-Sesi)"]` | Memilih sesi mana yang membatalkan limit `WAIT RETEST` (`12:00–13:30 NY` Lunch dan/atau `16:00–18:00 NY` Rollover). |
| Auto Hapus Setup Invalid (SL / Missed / Expired / Bias Flip) | `auto_rm_inval` | `IS`, `IM` | `false` | `bool` | Jika `true` dan `keep_hist=false`, hapus gambar setup yang batal/SL agar chart bersih. |
| Auto Hapus Setup Setelah Hit TP2 / BE (Selesai) | `auto_rm_tp2` | `IS`, `IM` | `false` | `bool` | Jika `true` dan `keep_hist=false`, hapus gambar setup setelah selesai mengenai TP2/BE. |
| Batas Kadaluarsa Limit Order (Bar, 0 = Tanpa Batas) | `max_fill_bars` | `IS`, `IM`, `SS`, `SM` | `30` | `0..500` | Jumlah bar maksimum limit `WAIT RETEST` menunggu tersentuh sebelum status menjadi `EXPIRED`. |
| Mode Backtest (Bekukan Riwayat Setup + Semua Annotasi) | `keep_hist` | `IS`, `IM` | `true` | `bool` | Membekukan gambar setup yang sudah selesai/UPG ke riwayat chart (terkelola oleh ring-buffer) alih-alih menghapusnya. |
| Mode Ringkas saat Backtest (Anti-Timeout, Hemat Objek) | `bt_compact_hist` | `IS` | `false` | `bool` | Jika `true`, pada bar historis hanya menyimpan label sinyal utama (tanpa garis ENTRY/SL/TP historis) untuk menghemat kuota objek TradingView. |
| Maks Riwayat Plan di Chart (Ring-Buffer) | `max_trade_vis` | `IM`, `SM` | `25` (`IM`) / `55` (`SM`) | `5..30` (`IM`) / `10..120` (`SM`) | Batas FIFO jumlah setup historis (`TradeVis`) di chart MTF sebelum yang terlama dihapus otomatis. |

---

### B.7 Group 6 (Ind) / Group 5 (Strat) — `GxT Triad SMT (SSMT + SMT Break + Strength Switch)`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mode Mesin SMT | `smt_mode` | `IS`, `IM`, `SS`, `SM` | `"Pair (2 Aset)"` / `"Pair (2 Aset)"` / `"Triad (GxT: 3 Aset)"` | `["Triad (GxT: 3 Aset)", "Pair (2 Aset)", "Off"]` | Memilih mode komparasi SMT 2 aset, 3 aset (GxT Triad lengkap), atau mematikan mesin SMT. |
| Aset Pembanding 1 (Comp1) | `sym_comp1` | `IS`, `IM`, `SS`, `SM` | `"OANDA:XAGUSD"` / `"FX:XAGUSD"` / `"OANDA:SPX500USD"` | `symbol` | Simbol pembanding utama (`Comp1`, samakan broker dengan chart utama untuk sinkronisasi candle). |
| Balik Korelasi Comp1 (Invert) | `inv_comp1` | `IS`, `IM`, `SS`, `SM` | `false` | `bool` | Membalik polaritas OHLC `Comp1` (aktifkan hanya jika berkorelasi terbalik dengan aset chart). |
| Aset Pembanding 2 (Comp2 - Triad) | `sym_comp2` | `IS`, `IM`, `SS`, `SM` | `"TVC:DXY"` / `"TVC:DXY"` / `"OANDA:US30USD"` | `symbol` | Simbol pembanding kedua khusus mode `Triad`. |
| Balik Korelasi Comp2 (Invert, mis. DXY) | `inv_comp2` | `IS`, `IM`, `SS`, `SM` | `true` / `true` / `false` | `bool` | Membalik polaritas OHLC `Comp2` (`true` untuk `TVC:DXY` vs Gold, `false` untuk `US30` vs `NAS100`). |
| Hidden SMT (Gunakan Body Candle) | `use_body_smt` | `IS`, `IM`, `SS`, `SM` | `false` | `bool` | Menggunakan harga *body* (`max/min(open, close)`) sebagai ganti *wick* (`high/low`) untuk mendeteksi divergensi SMT tersembunyi. |
| Ambang Close Proximity (% Range Siklus Lalu) | `smt_prox_pct` | `IS`, `IM`, `SS`, `SM` | `20.0` | `1.0..50.0` (`step 1.0`) | Batas jarak `%` aset tengah Triad terhadap ekstrem siklus lalu agar diklasifikasikan sebagai `CLOSE PROX` (`PROX`). |
| Strict Close Proximity (Tunggu SS / SMT Break / Manip) | `strict_close_prox` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Jika `true`, kondisi `PROX` belum dianggap terkonfirmasi untuk skor Rank/eksekusi sampai naik menjadi `MANIP`, `SMT BRK`, atau `SS ✓`. |
| Aktifkan SMT Break Reversal (Triad 2-vs-1) | `en_smt_break` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengizinkan status `SMT BRK` saat 2 dari 3 aset menyapu ekstrem siklus lalu sementara 1 aset bertahan. |
| Aktifkan Strength Switch (SS PSP 2-Bar) | `en_strength_sw` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengaktifkan deteksi *Strength Switch* (PSP 2-bar antar aset *leader* vs *laggard*) sebagai konfirmasi SMT level tertinggi (`SS ✓`). |
| Jendela Confluence SMT (Bar) | `smt_window` | `IS`, `IM`, `SS`, `SM` | `12` | `3..50` | Umur bar maksimum setelah SMT terakhir terkonfirmasi agar masih dihitung valid sebagai konfluensi saat MSS terjadi. |
| Tampilkan Garis SMT di Chart | `show_smt_ln` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Menggambar garis & label divergensi SMT di chart. |
| Maks Garis SMT di Chart | `max_smt_vis` | `IM`, `SS`, `SM` | `25` | `0..35` (`IM`) / `0..60` (`SS`/`SM`) | Kapasitas FIFO ring-buffer garis & label SMT di chart. |
| Hapus Garis SMT jika Invalid Total | `rm_inval_smt` | `IS`, `IM`, `SS`, `SM` | `false` (`IS`/`IM`) / `true` (`SS`/`SM`) | `bool` | Jika `false`, garis SMT yang batal berubah menjadi *dotted* bertag `x SMT`; jika `true`, garis langsung dihapus saat batal. |
| Aktifkan SMT 4H | `en_smt_4h` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 4 Jam (`4H`). |
| Aktifkan SMT 1H | `en_smt_1h` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 1 Jam (`1H`). |
| Aktifkan SMT Session (90m) | `en_smt_90m` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Mengaktifkan mesin SMT pada siklus 90 menit (`90m`; nonaktif otomatis saat `smt_feed_tf = "60m"`). |

---

### B.8 Group 7 (Ind) / Group 6 (Strat) — `Target TP (Hybrid DOL + StdDev) & Filter R:R`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mode Target TP | `tp_mode` | `IS`, `IM`, `SS`, `SM` | `"Hybrid (DOL + StdDev)"` | `["Hybrid (DOL + StdDev)", "StdDev Saja (-2 & -2.5 SD)", "CRT Opposite Range"]` | `Hybrid`: memadukan target DOL terdekat & proyeksi StdDev leg MSS; `StdDev Saja`: pakai `-sd_tp1` & `-sd_tp2` SD; `CRT`: 50% & sisi lawan candle CRT. |
| Level StdDev 1 (SD) | `sd_tp1` | `IS`, `IM`, `SS`, `SM` | `2.0` | `0.5..5.0` (`step 0.25`) | Pengali proyeksi *Standard Deviation* untuk `TP1` dari rentang leg MSS (`abs(ref_lvl - sl_raw)`). |
| Level StdDev 2 (SD) | `sd_tp2` | `IS`, `IM`, `SS`, `SM` | `2.5` | `1.0..6.0` (`step 0.25`) | Pengali proyeksi *Standard Deviation* untuk `TP2` (`eff_sd2 = max(sd_tp2, sd_tp1 + 0.25)`). |
| Maksimal R:R DOL untuk TP2 (Di atas ini pakai SD) | `max_dol_rr` | `IS`, `IM`, `SS`, `SM` | `6.0` | `2.5..15.0` (`step 0.5`) | Jika jarak DOL di atas batas ini, `TP2` otomatis memakai proyeksi `SD` agar target tetap realistis. |
| Maksimal R:R TP1 Universal (0 = Tanpa Batas) | `max_tp1_rr` | `IS`, `IM`, `SS`, `SM` | `3.0` | `0.0..15.0` (`step 0.25`) | Plafon R:R maksimum untuk `TP1` (mencegah target `-2 SD` terlalu jauh melampaui `3R`). |
| Maksimal R:R TP2 Universal (Min TP1+0.5R, 0 = Bebas) | `max_tp2_rr` | `IS`, `IM`, `SS`, `SM` | `4.0` | `0.0..20.0` (`step 0.25`) | Plafon R:R maksimum untuk `TP2` (otomatis minimal `TP1 + 0.5R`). |
| Guard Rintangan DOL (< Min R:R) | `dol_obs_mode` | `IS`, `IM`, `SS`, `SM` | `"Warn Only"` | `["Skip Setup", "Warn Only", "Ignore"]` | Tindakan jika ada ERL/HTF IRL penghalang di depan `TP1` dengan jarak `< min_rr`: tolak setup, tampilkan `⚠ DOL Obs`, atau abaikan. |
| Batasi TP Terhadap Sisa ADR Harian | `cap_tp_adr` | `IS`, `IM`, `SS`, `SM` | `false` | `bool` | Memotong `TP1`/`TP2` agar tidak melebihi batas estimasi sisa ADR harian (`day_l + d_adr` / `day_h - d_adr`) dengan tag ` (ADR)`. |
| Timeframe CRT (Khusus Mode CRT) | `crt_tf` | `IS`, `IM`, `SS`, `SM` | `"60"` | `timeframe` | Timeframe *Candle Range Theory* yang menjadi acuan `TP1 50%` dan `TP2 CRT` pada mode `CRT Opposite Range`. |
| Filter Minimal R:R (Abaikan jika di bawah) | `min_rr` | `IS`, `IM`, `SS`, `SM` | `2.0` | `1.0..5.0` (`step 0.25`) | Ambang *Risk-to-Reward* minimum agar sinyal diterbitkan. |
| Cek Minimal R:R ke | `rr_basis` | `IS`, `IM`, `SS`, `SM` | `"TP1"` | `["TP1", "TP2"]` | Memilih apakah filter `min_rr` diukur terhadap `TP1` atau `TP2`. |
| Panjang Garis Plan Aktif ke Kanan (Bar, Lane 6..40) | `extend_bars` | `IS`, `IM` | `22` | `6..40` | Panjang garis aktif `ENTRY`/`SL`/`TP1`/`TP2` ke kanan candle terakhir (dibatasi lane `6..40` agar tidak menabrak label `Compass` di lane `48+`). |

---

### B.9 Group 8 (Ind) — `Tampilan Visual (Garis 1px & Font 10)` & `Panel Checklist Live`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `IS` / `IM`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Batas Riwayat Kalkulasi (Bar, 0 = Semua) | `max_bars_hist` | `IS`, `IM` | `1500` | `0..10000` | Membatasi kalkulasi ke `N` bar terakhir untuk kecepatan chart (`0` = hitung seluruh bar tersedia di chart). |
| Gaya Garis ENTRY | `sty_entry` | `IS` | `"Solid"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `ENTRY`. |
| Gaya Garis TP / SL | `sty_tp_sl` | `IS` | `"Dotted"` | `["Solid", "Dashed", "Dotted"]` | Gaya garis level `SL`, `TP1`, dan `TP2`. |

*(Variabel lain di Group 8 `IS`/`IM`: `auto_stagger`, `stagger_step`, `show_panel`, `tbl_pos_in`, `font_sz` — lihat [Group 4 Compass](#group-4--4-tampilan-visual-garis-1px--font-10)).*

---

### B.10 Warna Anotasi & Visual (`IS`, `IM` — 24 Opsi `col_*`)

| Setting (UI TradingView) | Variabel | Skrip | Default (`IS` & `IM`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Turtle Soup (TS) | `col_ts` | `IS`, `IM` | `#ab47bc` | `color` | Warna garis & label `TS`, `TS+Disp`, `TS-2B`, dan `TS-2B+Disp`. |
| Sweep + Displace / Int Liq | `col_trig` | `IS`, `IM` | `#e65100` | `color` | Warna `Swp+Disp`, `Int SSL/BSL`, dan status tunggu MSS di panel. |
| IRL Tap / Entry / BE | `col_entry` | `IS`, `IM` | `#00838f` | `color` | Warna `IRL Tap`, garis `ENTRY`, pin `IN ✓`, garis/label `BE`, badge `UPG→`, dan baris `Quarter (SSMT)` panel `IM`. |
| Anotasi tCISD | `col_tcisd` | `IS`, `IM` | `#b45309` | `color` | Warna garis & label `tCISD (<TF>)`. |
| Anotasi iFVG | `col_ifvg` | `IS`, `IM` | `#1565c0` | `color` | Warna garis & label `iFVG (<TF>)`. |
| MSS Bullish | `col_mss_b` | `IS`, `IM` | `#089981` | `color` | Warna garis & label `MSS` arah Bullish. |
| MSS Bearish | `col_mss_s` | `IS`, `IM` | `#d32f2f` | `color` | Warna garis & label `MSS` arah Bearish. |
| SMT / SS Bullish | `col_smt_b` | `IS`, `IM` | `#00897b` | `color` | Warna garis & label SMT arah Bullish (`SS ✓`, `SMT BRK`, `MANIP`, `SMT`). |
| SMT / SS Bearish | `col_smt_s` | `IS`, `IM` | `#e53935` | `color` | Warna garis & label SMT arah Bearish. |
| Major ERL / Session | `col_erl` | `IS`, `IM` | `#1e5fd6` | `color` | Warna garis & label `ERL Sw H` / `ERL Sw L`. |
| Rank S / Profit | `col_rank_s` | `IS`, `IM` | `#008f39` | `color` | Warna label sinyal Rank `S` dan highlight Rank `S` di panel. |
| Garis Horizontal PQ H | `col_pq_h` | `IS`, `IM` | `#e65100` | `color` | Warna garis & label `PQ H` (High kuarter sebelumnya) di chart utama. |
| Garis Horizontal PQ L | `col_pq_l` | `IS`, `IM` | `#00838f` | `color` | Warna garis & label `PQ L` (Low kuarter sebelumnya) di chart utama. |
| Quarter Q1 (Accumulation) | `col_q1` | `IS`, `IM` | `#1e88e5` | `color` | Warna kotak kuarter `Q1` (dan `Q1/1`) di sub-pane QT bawah. |
| Quarter Q2 (Manipulation) | `col_q2` | `IS`, `IM` | `#d97706` | `color` | Warna kotak kuarter `Q2` (dan `Q2/x`) di sub-pane QT bawah. |
| Quarter Q3 (Distribution) | `col_q3` | `IS`, `IM` | `#00897b` | `color` | Warna kotak kuarter `Q3` (dan `Q3/x`) di sub-pane QT bawah. |
| Quarter Q4 (Continuation / X) | `col_q4` | `IS`, `IM` | `#c62828` | `color` | Warna kotak kuarter `Q4` (dan `Q4/x`) di sub-pane QT bawah. |

*(7 warna panel & umum lainnya — `col_bull`, `col_bear`, `col_warn`, `col_neut`, `col_bg`, `col_hdr`, `col_brd` — sudah tercantum pada [Group 4 Compass](#group-4--4-tampilan-visual-garis-1px--font-10)).*

---

### B.11 Group 9 (Ind) — `9. Dynamic Alert & Webhook (Essential)`

| Setting (UI TradingView) | Variabel | Skrip | Default | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Aktifkan Dynamic Alert (Webhook / Telegram / Discord) | `en_dyn_alert` | `IS`, `IM` | `false` | `bool` | Mengaktifkan pengiriman pesan dinamis `alert()` sekali per penutupan bar (`freq_once_per_bar_close`). |
| Format Pesan Dynamic Alert | `alert_fmt` | `IS`, `IM` | `"Teks Rapi (Telegram/App)"` | `["Teks Rapi (Telegram/App)", "JSON (Webhook Bot)"]` | Memilih format pesan terstruktur siap baca untuk Telegram/Discord atau payload JSON ketat (nilai `na` menjadi `null`) untuk bot webhook. |
| Kirim Alert saat Limit Terisi (FILLED ✓) | `alert_on_fill` | `IS`, `IM` | `true` | `bool` | Mengirim alert dinamis ketika limit order `WAIT RETEST` tersentuh dan terisi. |
| Kirim Alert saat TP1 / BE Trigger | `alert_on_tp1` | `IS`, `IM` | `true` | `bool` | Mengirim alert dinamis saat `TP1` tercapai atau saat SL bergeser ke `BE (1:1 R)` / `TP1 HIT (BE)`. |
| Kirim Alert saat Selesai (TP2 / BE / SL) | `alert_on_exit` | `IS`, `IM` | `false` | `bool` | Mengirim alert penutupan akhir trade (`HIT TP2 ✓`, `HIT BE ✓`, `HIT SL ✗`, `MISSED`, `EXPIRED`, `INVALID`) memakai snapshot trade yang tersimpan. |

---

### B.12 Group 7 (Strat) — `7. Jendela Backtest (Essential 10K), 3-Sesi, Sizing & Statistik`

| Setting (UI TradingView) | Variabel | Skrip | Default | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Jumlah Bar Jendela Backtest (0 = Semua 10K) | `bt_bars_win` | `SS`, `SM` | `0` | `0..10000` (`step 250`) | Membatasi jendela evaluasi strategi pada `N` bar terakhir (`0` = hitung seluruh 10.000 bar Essential). |
| Geser Jendela ke Belakang (Bar Offset, 0 = Terbaru) | `bt_offset_bars` | `SS`, `SM` | `0` | `0..9500` (`step 250`) | Menggeser jendela backtest mundur sebanyak `N` bar untuk menguji potongan periode (*out-of-sample*) secara terpisah. |
| Mode Sizing Strategy Tester | `bt_size_mode` | `SS`, `SM` | `"Normalized 1R (Custom USD/Trade)"` *(di UI: `Normalized 1R (Custom $/Trade)`)* | `["Normalized 1R (Custom $/Trade)", "Fixed 2 Units (Split 1+1)"]` | `Normalized 1R`: menghitung ukuran lot/unit otomatis agar risiko per trade tepat sebesar `bt_risk_usd`; `Fixed 2 Units`: selalu pakai `2` kontrak/unit (`1` TP1 + `1` TP2). |
| Nilai 1R Backtest (USD per Trade) | `bt_risk_usd` | `SS`, `SM` | `100.0` | `10.0..10000.0` (`step 10.0`) | Nominal dolar (mis. `` `$100.00` ``) untuk risiko `1R` per setup pada mode `Normalized 1R`. *(Judul UI: `Nilai 1R Backtest ($ per Trade)`).* |
| Mode Annotasi Backtest | `annot_mode` | `SS`, `SM` | `"Full Packed (~80 Trade)"` | `["Full Packed (~80 Trade)", "Full Classic (~42 Trade)", "Compact (~200 Trade)", "Stats Only (Tercepat)"]` | Mengatur detail objek gambar per trade agar tidak menabrak batas `500` label/garis TradingView (`Full Classic` lengkap dengan label level; `Stats Only` mematikan seluruh gambar trade). |
| Tampilkan Shading 3 Sesi (Asia / London / NY) | `show_sess_bg` | `SS`, `SM` | `true` | `bool` | Menggambar shading latar sesi `ASIA`, `LDN`, dan `NY`/`NY PM` di chart strategi. |
| Tampilkan Label Awal 3 Sesi di Chart | `show_sess_lbl` | `SS`, `SM` | `true` | `bool` | Menggambar label teks awal sesi (`ASIA`, `LDN`, `NY`/`NY AM`, `NY PM`) di atas candle pembuka sesi. |
| Maks Label Sesi di Chart (Ring-Buffer) | `max_sess_vis` | `SS`, `SM` | `36` | `0..150` | Batas FIFO jumlah label awal sesi di chart. |
| Pertahankan Setup Missed / Expired / Invalid di Chart | `show_unfilled` | `SS`, `SM` | `true` | `bool` | Mempertahankan riwayat visual limit order yang batal/kedaluwarsa agar dapat diaudit langsung di chart. |
| Tampilkan Dashboard Statistik Backtest | `show_dashboard` | `SS`, `SM` | `true` | `bool` | Menampilkan/menyembunyikan tabel *Dashboard* 18-baris (`SS`) atau 22-baris (`SM`). |

*(Variabel lain di Group 7 `SS`/`SM`: `show_swp_lbl`, `show_conf_lbl`, `show_mss_lbl`, `show_smt_ln`, `max_smt_vis`, `font_sz` — lihat [B.4](#b4-group-3--3-garis-likuiditas-turtle-soup--anti-run), [B.5](#b5-group-4--4-mss-ltf-fvg--tcisd--ifvg-entry-sl--lifecycle), [B.7](#b7-group-6-ind--group-5-strat--gxt-triad-smt-ssmt--smt-break--strength-switch), dan [B.0 Group 4](#group-4--4-tampilan-visual-garis-1px--font-10)).*

---

### B.13 Group 10 (Ind) / Group 8 (Strat) — `Guard Tambahan & Diagnostik Essential`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Min Jarak SL (% Harga, 0 = Nonaktif, mis. 0.10) | `min_sl_pct` | `IS`, `IM`, `SS`, `SM` | `0.0` / `0.1` / `0.0` | `0.0..2.0` (`step 0.02`) | Lantai minimum jarak SL berbasis `%` harga (`ent_p × min_sl_pct / 100`, diambil nilai terbesar bersama `min_sl_atr`) untuk mencegah *micro-SL* tergerus spread/komisi broker (`0.10%` terkunci pada XAUUSD). |
| Timeframe Feed Data SMT (Solusi 10K Replay) | `smt_feed_tf` | `IM`, `SS`, `SM` | `"Chart TF (Default)"` | `["Chart TF (Default)", "15m (~5.5 Bln)", "30m (~10.5 Bln)", "60m (~21 Bln, 1H/4H)"]` | Meminta data `Comp1`/`Comp2` pada TF lebih tinggi (`15m`/`30m`/`60m`) agar batas `5K/10K` bar TradingView Essential tetap mengaktifkan SMT berbulan-bulan ke belakang saat backtest/replay di `M5`. |

---

### B.14 Group 11 (`IM`) / Group 9 (`SM`) — `Multi-TF Alignment (MSS M15>M5>M3 + LTF Sweep Fallback)`

| Setting (UI TradingView) | Variabel | Skrip | Default (`IM` / `SM`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Aktifkan MSS Timeframe M15 (Prioritas 1) | `en_mss_m15` | `IM`, `SM` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M15` (prioritas tertinggi bila terjadi bersamaan di satu bar). |
| Aktifkan MSS Timeframe M5 (Prioritas 2) | `en_mss_m5` | `IM`, `SM` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M5` (aktif saat chart `<= M5`). |
| Aktifkan MSS Timeframe M3 (Prioritas 3, Chart <= M3) | `en_mss_m3` | `IM`, `SM` | `true` | `bool` | Mengaktifkan mesin deteksi MSS `M3` (aktif hanya saat chart `<= M3`). |
| Izinkan Fallback Sweep/TS dari M5 (untuk MSS M15) | `en_swp_m5` | `IM`, `SM` | `true` | `bool` | Mengizinkan sapuan internal yang terjadi di `M5` memicu `MSS M15`. |
| Izinkan Fallback Sweep/TS dari M3 (untuk MSS M15/M5) | `en_swp_m3` | `IM`, `SM` | `true` | `bool` | Mengizinkan sapuan internal di `M3` (via bucketing intrabar 1m) memicu `MSS M15` atau `M5`. |
| Izinkan Fallback Sweep/TS dari M1 (untuk MSS M15/M5/M3) | `en_swp_m1` | `IM`, `SM` | `true` | `bool` | Mengizinkan sapuan/TS di `M1` (`TS (M1)`) melalui `request.security_lower_tf("1")` memicu `MSS M15/M5/M3`. |
| Auto-Upgrade Limit WAIT RETEST ke MSS TF Lebih Besar | `en_htf_auto_upgrade` | `IM`, `SM` | `true` | `bool` | Otomatis meng-upgrade limit `WAIT RETEST` dari TF lebih rendah ke TF MSS lebih tinggi searah bias (`UPG→<TF>`). |
| Ambang Peringatan Sync LTF 1m (%) | `ltf_min_sync_warn` | `IM`, `SM` | `80.0` | `10.0..100.0` (`step 5.0`) | Batas `%` cakupan data intrabar 1m pada `MTF Engine` / baris 21 dashboard sebelum indikator warna berubah kuning/merah. |

*(Variabel `max_trade_vis` di Group 9 `SM` / Group 5 `IM` sudah tercantum pada [B.6](#b6-group-5-ind--5-proteksi-plan-aktif-pembersihan--lifecycle)).*

---

### B.15 Group 11/12 (Ind) / Group 10 (Strat) — `Buffer Entry tCISD / iFVG`

| Setting (UI TradingView) | Variabel | Skrip | Default (`Core` / `XAU` / `NQ`) | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mode Buffer Entry tCISD/iFVG | `conf_ent_buf_mode` | `IS`, `IM`, `SS`, `SM` | `"Points"` / `"Points"` / `"Off"` | `["Off", "Points", "Ticks", "ATR Fraction"]` | Menggeser harga *limit entry* `tCISD` / `iFVG` sedikit ke arah harga saat ini (di-clamp aman agar tidak melewati `close - mintick`) supaya lebih mudah terisi (*fill*). |
| Nilai Buffer Entry tCISD/iFVG (XAU: 1.0 = 10 Pips) | `conf_ent_buf_val` | `IS`, `IM`, `SS`, `SM` | `1.0` / `1.0` / `0.0` | `0.0..200.0` (`step 0.1`) | Besaran geseran harga limit sesuai `conf_ent_buf_mode` (XAUUSD: `1.0` = `` `$1.00` `` = 10 pips). |

---

### B.16 Group 12/13 (Ind) / Group 11 (Strat) — `Kotak Quarter Horizontal` & `Anotasi On-Track`

| Setting (UI TradingView) | Variabel | Skrip | Default | Opsi / Range | Efek ke Perilaku Skrip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tampilkan Daily Cycle (6H: Q1 Asia / Q2 LDN / Q3 NY / Q4 PM) | `show_qt_daily` | `IS`, `IM` | `true` | `bool` | Menampilkan baris kuarter harian 6-jam di sub-pane QT bawah (`TF <= 6H`). |
| Tampilkan 90-Min Cycle (Q1-Q4 per Sesi — SSMT) | `show_qt_90m` | `IS`, `IM` | `true` | `bool` | Menampilkan baris kuarter 90-menit di sub-pane QT bawah (`TF <= 90m`). |
| Tampilkan Micro Cycle (22.5m: Q1/1..Q4/4, TF <= M15) | `show_qt_micro` | `IS`, `IM` | `true` | `bool` | Menampilkan baris sub-kuarter 22.5 menit di sub-pane QT bawah (`TF <= M15`). |
| Tampilkan Weekly Cycle (Sen=Q1..Kam=Q4) | `show_qt_weekly` | `IS`, `IM` | `false` | `bool` | Menampilkan baris kuarter mingguan (`Q1..Q4`, `Fri`, `Other`) di sub-pane QT bawah. |
| Tampilkan Label Q1-Q4 di Kotak Quarter | `show_qt_lbl` | `IS`, `IM` | `true` | `bool` | Menampilkan teks label di dalam setiap kotak kuarter sub-pane QT bawah. |
| Garis Horizontal PQ H / PQ L di Chart Utama (SSMT) | `show_q_hl` | `IS`, `IM`, `SS`, `SM` | `true` | `bool` | Menggambar garis `PQ H` dan `PQ L` (High/Low kuarter sebelumnya) di chart utama (`force_overlay=true` di indikator). |
| Siklus Garis PQ H / PQ L (Chart Utama) | `q_hl_cycle` | `IS`, `IM` | `"90m"` | `["90m", "Daily (6H)", "1H", "4H"]` | Menentukan durasi siklus acuan untuk garis `PQ H / PQ L` dan baris `Quarter (SSMT)` panel `IM`. |
| Tampilkan Kotak Quarter Horizontal di Bawah Chart | `show_q_box` | `SS`, `SM` | `true` | `bool` | Menampilkan pita kotak `Q1..Q4` di bagian bawah chart utama strategi (`overlay=true`). |
| Siklus Kotak Quarter (SSMT) | `q_cycle_mode` | `SS`, `SM` | `"90m (Sesi Q1-Q4)"` | `["90m (Sesi Q1-Q4)", "6H (Harian Q1-Q4)", "1H (4H Q1-Q4)", "4H (Harian 4H)"]` | Memilih durasi siklus pita kuarter strategi dan garis `PQ H / PQ L`. |
| Garis Vertikal Batas Awal Quarter | `show_q_vline` | `SS`, `SM` | `false` | `bool` | Menggambar garis vertikal tipis penanda pergantian kuarter di chart strategi. |
| Maks Kotak Quarter di Chart (Ring-Buffer) | `max_q_vis` | `SS`, `SM` | `16` | `4..40` | Batas FIFO jumlah kotak kuarter historis pada pita strategi. |
| Minimal Bar ke Belakang (Anotasi On-Track) | `min_annot_bars` | `IS`, `IM` | `500` | `50..3000` (`step 50`) | Rentang minimum bar ke belakang dari bar terakhir tempat seluruh anotasi *on-track* (`TS`, `Sweep`, `IRL Tap`, `tCISD`, `iFVG`, `MSS`, dan QT) direkam secara permanen. |
| Maks Garis/Label Struktur On-Track (Ring-Buffer) | `max_ontrack_vis` | `IS`, `IM` | `180` | `40..220` (`IS`) / `40..200` (`IM`) (`step 20`) | Kapasitas FIFO ring-buffer pasangan garis+label *on-track* agar tidak melampaui limit `500` objek TradingView. |

---

## Bagian C — Quick Reference ("Mau Hasil Apa → Ubah Opsi Mana")

| Tujuan / Kasus Penggunaan | Skrip | Opsi yang Diubah & Nilai Rekomendasi |
| :--- | :--- | :--- |
| **Matikan Early Entry (wajib tunggu MSS penuh)** | `IS`, `IM` | `early_mode` = `"Off (Wajib MSS)"` |
| **Early Entry lebih agresif (boleh di luar KZ / tanpa POI)** | `IS`, `IM` | `early_mode` = `"iFVG Saja"` / `"tCISD Saja"`, `early_req_kz` = `false`, `early_req_poi` = `false` |
| **Hentikan sinyal berlawanan arah secara visual (`[CB]`)** | `IS`, `IM` | `counter_swp_mode` = `"Off (Bias Saja)"` |
| **Tampilkan lebih banyak setup (termasuk Rank B atau C)** | `IS`, `IM`, `SS`, `SM` | `min_rank_in` = `"B (Min 3/5)"` atau `"C (Semua Trigger + MSS)"` |
| **Izinkan SMT bekerja lebih panjang di backtest 10K M5** | `IM`, `SS`, `SM` | `smt_feed_tf` = `"30m (~10.5 Bln)"` (4H/1H/90m aktif) atau `"60m (~21 Bln, 1H/4H)"` |
| **Uji 100% tanpa Gatekeeper harian/sesi di Strategy Tester** | `SS`, `SM` | `gate_mode` = `"Off (Backtest / Bebas)"` |
| **Pakai Pure ICT Swing SL (tanpa lantai ATR, skip micro-SL)** | `IS`, `IM`, `SS`, `SM` | `min_sl_atr` = `0.0`, `min_sl_action` = `"Skip Setup"`, `min_sl_pct` = `0.10`, `sl_buf_mode` = `"Points"` |
| **Limit `tCISD`/`iFVG` sulit terisi (terlalu jauh dari close)** | `IS`, `IM`, `SS`, `SM` | `conf_ent_buf_mode` = `"Points"` / `"Ticks"` + naikkan `conf_ent_buf_val` |
| **Uji hold penuh ke TP2 tanpa partial close / BE** | `SS`, `SM` (`IS`/`IM`) | `be_trigger_mode` = `"Off (Hold Full ke TP2)"`, `tp1_qty_pct` = `0` (khusus `SS`/`SM`) |
| **Backtest super cepat tanpa gambar trade (hanya dashboard)** | `SS`, `SM` | `annot_mode` = `"Stats Only (Tercepat)"` |
| **Aktifkan bot webhook JSON / Telegram live** | `IS`, `IM` | `en_dyn_alert` = `true`, `alert_fmt` = `"JSON (Webhook Bot)"` / `"Teks Rapi (Telegram/App)"` |
| **Chart terasa lambat / objek penuh di indikator live** | `IS`, `IM` | Turunkan `max_bars_hist` (`800–1500`) atau `max_ontrack_vis` (`100–140`), atau aktifkan `bt_compact_hist = true` (`IS`) |

### Pengingat Setup Penting di TradingView
1. **Wajib Remove & Re-Add untuk Panel QT Bawah (`IS` `v6.5` & `IM` `v1.0`)**: kedua indikator memakai `overlay=false` + `force_overlay=true` untuk merender sub-pane *Quarterly Theory* di bawah chart utama. Jika memperbarui dari versi lama (`overlay=true`), **hapus (Remove)** indikator lama terlebih dahulu lalu **Add to chart** ulang.
2. **Wajib Reset Settings Setelah Update Skrip**: setiap kali mengganti/paste versi skrip baru di TradingView, klik **Settings → Defaults → Reset settings** agar pemetaan nilai persisten TradingView tidak menggeser opsi enum (seperti `bias_align_mode` bergeser ke `"4H Only"`).
3. **Kalibrasi Bawaan XAUUSD vs NASDAQ**:
   - **XAUUSD** (`pairs/xauusd/`): `sess_ny = "0700-1000"`, `en_asia_kz = true`, `en_ldnc_kz = true`, `en_nypm_kz = false`, `en_macros = false`, `adr_avoid_pct = 85.0` (`AVOID`), `fri_pm_hour = 11`, `smt_mode = "Pair (2 Aset)"` (`FX:XAGUSD`), `sl_buf_mode = "Points"` (`0.5`), `min_sl_atr = 0.0`, `min_sl_action = "Skip Setup"`, `min_sl_pct = 0.10`, `conf_ent_buf_mode = "Points"` (`1.0`), `use_smooth_atr = false`, `disp_atr_mult = 0.65`, `run_atr_max = 1.2`.
   - **NASDAQ** (`pairs/nasdaq/`): `sess_ny = "0830-1100"`, `en_asia_kz = false`, `en_ldnc_kz = false`, `en_nypm_kz = true`, `en_macros = true`, `adr_avoid_pct = 100.0` (`CAUTION`), `fri_pm_hour = 12`, `smt_mode = "Triad (GxT: 3 Aset)"` (`OANDA:SPX500USD` + `OANDA:US30USD`, `inv_comp2 = false`), `sl_buf_mode = "ATR Fraction"` (`0.12`), `min_sl_atr = 0.6`, `min_sl_action = "Perluas SL ke Min ATR"`, `min_sl_pct = 0.0`, `conf_ent_buf_mode = "Off"` (`0.0`), `use_smooth_atr = true`, `disp_atr_mult = 0.7`, `run_atr_max = 1.35`, serta `use_prev_rth_erl` / `show_prev_rth` / `show_open_0930` / `show_nwog_ndog` / `show_nypm_hl` = `true`.
