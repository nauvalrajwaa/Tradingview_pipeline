# Audit Teknis & Evaluasi Menyeluruh (`1.Compass` v2 & `2.Trigger` v5.3)

Audit dilakukan secara *line-by-line* terhadap `core/compass_map.pine` (`549` baris) dan `core/trigger_position.pine` (`2.374` baris) dalam konteks:
1. Akurasi sinyal & bebas *repainting* / *look-ahead bias*,
2. Kebenaran logika eksekusi ICT & manajemen posisi,
3. Batasan teknis akun **TradingView Free** (2 indikator/chart, delay data futures, limit objek gambar & alert),
4. Kesiapan untuk dua pair dengan karakter berbeda: **XAUUSD** dan **NASDAQ**.

---

## 1. Ringkasan Kekuatan (Hal yang Sudah Sangat Baik)

- **Disiplin mekanis yang kuat**: Alur `Gatekeeper -> Bias -> Sweep/IRL -> Anti-Run -> MSS -> 5-Pillar Rank -> Min R:R` sangat cocok untuk akun Funded karena menghilangkan keputusan emosional.
- **Arsitektur 2-slot yang cerdas**: Pembagian makro (`1.Compass`, 5 `request.security`) dan eksekusi (`2.Trigger`, 5 `request.security`) sangat hemat terhadap limit TradingView (`max 40 request.security`, `0/64 plot()`).
- **Kualitas visual & UX terjaga**: Garis `1px`, label transparan, `barstate.islast` untuk objek dinamis, auto-staggering anti-tumpuk, serta clamping `first_bar_t` agar garis tidak melampaui bar pertama chart.
- **Pola ERL W/D yang benar**: Penggunaan `[high[1], low[1]]` dengan `lookahead=barmerge.lookahead_on` (`compass_map:93-94`, `trigger_position:271-272`) sudah tepat untuk level hari/minggu selesai tanpa *repaint*.
- **Matematika SMT invert & QT anchor rapi**: Negasi `inv_comp` menukar `-high`/`-low` dengan benar (`trigger_position:287-290`), dan anchor Quarterly Theory `18:00 NY` (`time + 21600000`) konsisten di kedua skrip.

---

## 2. Temuan Audit Kritis — `[BLOCKER]` (Wajib Diperbaiki Pertama)

### B1. Desinkronisasi `f_htf_bias()` Historis vs Real-Time (*Double-Lag Trap*)
- **Lokasi**: `core/compass_map.pine:68-97`, `core/trigger_position.pine:171-269`
- **Akar Masalah**: Di dalam `f_htf_bias()`, kode sudah membaca candle tertutup sebelumnya (`open[1], high[1], low[1], close[1]` vs `high[2], low[2]`), tetapi dipanggil dengan `lookahead=barmerge.lookahead_off`.
- **Dampak**:
  - Pada **bar historis** selama bar HTF `T`, `lookahead_off` mengembalikan hasil bar `T-1`, yang di dalamnya membaca `T-2 vs T-3` (**terlambat 2 bar HTF**).
  - Pada **bar real-time** selama bar HTF `T`, Pine mengevaluasi bar `T` yang sedang berjalan, sehingga membaca `T-1 vs T-2` (**terlambat 1 bar HTF**).
  - Akibatnya, saat Anda me-refresh/reload chart setelah sesi live selesai, arah `htf_bias`, `allow_bull`/`allow_bear`, invalidasi `INVALID (BIAS)` (`:1307`), dan peringatan `CAUTION: BIAS KONFLIK` (`compass_map:295`) **bisa bergeser** dibanding yang terlihat saat live!
- **Solusi**: Karena `f_htf_bias()` secara ketat hanya mengakses indeks `[1]` dan `[2]` (data candle yang sudah tutup), ganti `lookahead=barmerge.lookahead_off` menjadi **`lookahead=barmerge.lookahead_on`** (sama seperti pola W/D ERL pada baris `:93-94`).

### B2. Repainting Real-Time pada Zona `HTF IRL FVG`
- **Lokasi**: `core/trigger_position.pine:196-270`
- **Akar Masalah**: `f_htf_irl_fvg()` mengecek pembentukan FVG (`low > high[2] and close[1] > open[1]`) dan mitigasi (`close < bf_bot`) memakai `low`, `high`, `close` **tanpa offset `[1]`** dengan `lookahead_off`.
- **Dampak**: Saat candle `H1`/`4H`/`D` masih berjalan (belum tutup), zona HTF IRL bisa muncul-hilang atau terhapus *intrabar*, memicu sinyal live `IRL Tap` (`:1465, :1514`) atau menggeser target DOL (`:1754`) yang menghilang setelah refresh.
- **Solusi**: Evaluasi pembentukan dan mitigasi HTF FVG hanya pada candle HTF tertutup (`[1]` vs `[3]` + `lookahead_on` atau gunakan `barstate.isconfirmed` di konteks HTF / `request.security` bergeser `[1]`).

### B3. "Break-Even" Palsu Setelah TP1 (`lp_sl` Tidak Pernah Bergeser)
- **Lokasi**: `core/trigger_position.pine:1303, :1326, :1340-1342, :1351-1352`
- **Akar Masalah**: Ketika harga menyentuh `TP1`, kode hanya mengubah teks `lp_status := "TP1 HIT (BE)"`, tetapi **`lp_sl` tidak pernah dipindahkan ke `lp_entry`**. Baris `:1303` tetap mengecek `low <= lp_sl` (SL awal).
- **Dampak**: Label `"BE / SL"` sebenarnya baru aktif saat harga berbalik menyentuh **SL awal (`-1R`)**, bukan titik Break-Even — ini mendistorsi evaluasi backtest visual (`keep_hist=true`) dan status panel live.
- **Solusi**: Saat `TP1` tersentuh, pindahkan `lp_sl := lp_entry` (dengan opsi offset BE kecil untuk menutup komisi), perbarui garis `lp_ln_sl` + label `BE` dengan warna netral/hijau.

### B4. SMT yang Sudah Invalid Tetap Memberi Skor `+1` (Rank S Palsu)
- **Lokasi**: `core/trigger_position.pine:791-794, :823-826, :922-949`
- **Akar Masalah**: Ketika kedua simbol menyapu level (`bear_both` / `bull_both`), garis SMT dihapus (`rm_inval_smt=true`) dan `bear_active`/`bull_active` menjadi `false`. Namun variabel memori **`last_bsmt_bar` / `last_ssmt_bar` tidak pernah dibersihkan**.
- **Dampak**: `get_smt_confluence()` (`:938, :947`) jatuh ke cabang `else if (bar_index - last_bsmt_bar) <= smt_window` dan tetap mengembalikan tag SMT selama 12 bar berikutnya, sehingga setup yang SMT-nya sudah batal tetap bisa mendapat **Rank S**.
- **Solusi**: Simpan timestamp per siklus (`4H`/`1H`/`90m`) dan reset timestamp siklus tersebut ke `na` begitu siklus bersangkutan masuk kondisi `bear_both`/`bull_both`.

### B5. Bug Feed SMT Cross-Symbol & Risiko Delay TradingView Free
- **Lokasi**: `core/trigger_position.pine:55, :273`
- **Akar Masalah**:
  1. Default `sym_comp = "OANDA:XAGUSD"` bersifat hardcoded tanpa pengaman untuk NASDAQ.
  2. `request.security(sym_comp, ...)` memakai default `gaps=barmerge.gaps_off`, sehingga saat simbol pembanding (mis. `TVC:DXY`) memiliki jam tutup berbeda/bar kosong, TradingView melakukan *forward-fill* bar lama dan memicu **phantom SMT** (divergence palsu).
  3. Pada **TradingView Free**, data futures CME (`CME_MINI:ES1!`, `CME_MINI:NQ1!`) memiliki **delay 10 menit**. Jika dibandingkan dengan CFD real-time (`US100`/`NAS100`), seluruh kalkulasi SMT menjadi korup secara diam-diam.
- **Solusi**: Tambahkan cek kesamaan `time` simbol pembanding (`comp_t == time`) sebelum mengupdate `SmtState`, buat preset simbol CFD real-time yang cocok untuk NASDAQ (`OANDA:SPX500USD` / `PEPPERSTONE:US500`), dan tampilkan peringatan di panel bila data SMT stale/mismatched.

---

## 3. Temuan Audit Logika & Edge Case — `[MAJOR]`

| # | Masalah | Lokasi | Dampak & Rekomendasi Perbaikan |
| :---: | :--- | :--- | :--- |
| **M1** | **Poin Narasi gratis meski DOL `na`** | `trigger_position:973-976, :992-993, :1755` | `f_resolve_narr_dol()` tetap mengisi `narr_s := "IRL->ERL"` / `"ERL->IRL"` walau `erl_ok == false` dan `irl_ok == false` (`dol_p = na`). Akibatnya `c_narr` jadi `true` (+1 poin) padahal target `"StdDev Only"`. **Fix**: Set `narr_s := ""` bila `na(dol_p)`. |
| **M2** | **`down_run_open`/`up_run_open` basi + Doji memutus run** | `trigger_position:657-673, :1443, :1454, :1543-1545` | `fresh_down` menerima run hingga 15 bar lalu tanpa mengecek apakah open run itu sudah ditembus sebelumnya → bisa memberi `tCISD` dan `disp_ok = true` secara instan tanpa displacement nyata. Selain itu candle doji (`close[1] == open[1]`) memutus rangkaian run. **Fix**: Invalidasi run jika sudah ditembus sebelum sweep, dan abaikan doji saat menghitung run beruntun. |
| **M3** | **Internal Sweep menimpa Candidate ERL aktif** | `trigger_position:1441-1449, :1490-1498` | Jika `bc_act == true` sedang menunggu reclaim ERL Sweep lalu muncul `int_swp_l`, `bc_src` tertimpa menjadi `"Int"` dan `bc_lvl`/`bc_bar` di-reset. **Fix**: Jangan izinkan `int_swp` menimpa candidate `"ERL"` yang masih aktif. |
| **M4** | **FVG 1-tick tanpa filter & limit di FVG sudah termitigasi** | `trigger_position:516-524, :1057, :1592, :1716-1717` | Tidak ada ambang ukuran minimum FVG (`min_fvg_atr`), sehingga gap 1 tick bisa menimpa FVG valid; juga tidak ada cek apakah `bull_disp_fvg` sudah terisi/termitigasi sebelum MSS. **Fix**: Filter `gap >= atr_val * 0.15` dan validasi unmitigated sebelum menjadi level Limit Entry. |
| **M5** | **MSS tanpa syarat displacement & Plan aktif tertimpa diam-diam** | `trigger_position:1737, :1783-1784` | Close 1 tick di atas pivot sudah dianggap MSS (dan `req_disp_on_ts=false` meloloskan TS tanpa displacement). Selain itu sinyal baru langsung menimpa plan yang sedang `FILLED ✓` / `TP1 HIT (BE)` tanpa `end_tag`. **Fix**: Tambah opsi proteksi agar plan `FILLED` tidak tertimpa sebelum selesai (atau tampilkan penanda jelas), dan opsional syarat body/displacement pada MSS. |
| **M6** | **Ketidakkonsistenan sesi & batas TF** | `compass_map:63, :95-97, :181`; `trigger_position:269, :307, :379-384` | (a) `trigger_position:379` lupa syarat `not in_s` (berbeda dari `compass_map:267`), sehingga Asia H/L kemarin bisa dianggap tersapu *di dalam* sesi Asia hari ini. (b) Tidak ada proteksi `request.security` bila TF chart lebih tinggi dari TF request (mis. chart Daily memanggil `60m`). (c) `is_intraday <= 14400` (4H) membuat Lunch `12:00-13:30` dan SB 1 jam melenceng di TF 1H–4H. (d) `timeframe.change("D")` mengikuti rollover broker (bisa terganggu candle Minggu pendek). |
| **M7** | **Objek gambar terhapus di Mode Backtest (`keep_hist=true`)** | `trigger_position:756-759, :1224-1297` | Tiap setup yang dibekukan menahan ~19 objek (8 garis + 11 label), ditambah garis SMT historis yang tidak dihapus. Dengan batas `500` garis/label, riwayat visual mulai tergeser setelah **~20–26 trade**. **Solusi**: Bangun `strategy()` mirror terpisah untuk backtest statistik penuh. |
| **M8** | **Blind spot Hybrid TP & validasi input** | `trigger_position:67-68, :1020-1050` | Jika ada DOL berlawanan yang lebih dekat dari `SD1` tetapi `rr_dol < min_rr`, semua cabang `if/else` gagal dan TP jatuh ke `SD1`/`SD2` (menembus rintangan likuiditas HTF tanpa peringatan!). Selain itu tidak ada validasi `sd_tp2 > sd_tp1`, dan cabang `near_sd1` (`:1029-1030`) dapat mengubah harga `tp2_p` namun label tetap menulis `-2.5SD`. |
| **M9** | **Perbedaan estimasi Panel Live vs Eksekusi + Leakage Narasi** | `trigger_position:1750-1754, :2299-2301, :2324-2331` | Panel memakai `close` dan `min_dist = 0.5*ATR` untuk estimasi `"Est. RANK S"`, sedangkan saat MSS eksekusi memakai `ent_p` dan `max(sl_d*1.2, 0.3*ATR)` → estimasi bisa meleset. Lookback `has_erl`/`has_irl` (`23–26` bar) juga bisa membocorkan sweep lama yang tidak berkaitan ke setup baru. |

---

## 4. Temuan `[MINOR]`, Batasan TradingView Free, & Maintainability

1. **Batasan Alert di TradingView Free**: Terdapat total 6 `alertcondition()` (`compass_map:546-549`, `trigger_position:2373-2374`), namun akun **TradingView Free** sangat membatasi/tidak mendukung alert teknikal indikator penuh seperti Essential+. Selain itu `alertcondition(daily_avoid, ...)` (`compass_map:549`) tidak memakai *rising edge* (`daily_avoid and not daily_avoid[1]`), sehingga bila nanti upgrade akun, alert akan spam di setiap bar.
2. **Compass & Trigger belum sinkron**:
   - `2.Trigger` **tidak membaca** status `Daily AVOID`, `NY Lunch`, `Rollover`, atau `Kill Zone` dari `1.Compass` → tetap memunculkan sinyal & plan saat jam terlarang.
   - `1.Compass` mengecek bias `D + 4H (+1H)`, sedangkan `2.Trigger` hanya memfilter dengan **`1H`** (`:11`).
   - Input jam sesi bisa diedit di `1.Compass` (`:21, :23, :25`), tetapi di-hardcode di `2.Trigger` (`:387-389`).
   - `1.Compass` menandai sweep PDH/PDL/PWH/PWL *intrabar* (`:218-225`), sedangkan `2.Trigger` menunggu `barstate.isconfirmed` (`:430-450`).
3. **Belum ada Position Sizing** meskipun nama skrip awalnya `trigger_position.pinescript`: belum ada perhitungan lot/kontrak otomatis dari *Account Balance*, *Risk %*, *Funded Daily DD Limit*, dan jarak SL (`syminfo.pointvalue`).
4. **Duplikasi kode besar di `trigger_position.pine`**: ~650 baris logika BUY vs SELL (`:1440-2080`) adalah salinan cermin, ditambah 8 blok pembersihan handle garis/label berulang (`:1388-2080`) dan duplikasi `f_htf_bias()` + `f_stagger_x()` lintas dua file. Sangat rentan bug asimetris saat menambah fitur.
5. **Kepadatan UI pada layar laptop**: Panel `1.Compass` (9 baris, Top Right) + `2.Trigger` (13 baris, Bottom Right) = 22 baris vertikal di sisi kanan; koordinat stagger label sisi kanan tidak saling tahu antara Indikator 1 (`ext_erl_base=30`) dan Indikator 2 (`extend_bars=24` yang bisa geser hingga `38–45`).
6. **Detail kecil lain**:
   - `compass_map:295`: `htf_conflict` mengabaikan `bias_1h` (bisa tampil `CLEAN` walau baris HTF Bias kuning).
   - `compass_map:455`: Status PO3 selalu melabeli `< TDO` sebagai `"Buy PO3"` dan `> TDO` sebagai `"Sell PO3"` tanpa melihat Daily bias.
   - `trigger_position:1350, :1379`: Bila `auto_rm_inval=false` atau `auto_rm_tp2=false`, plan mati tetap berstatus `lp_exists=true` dan garisnya terus memanjang.
   - `trigger_position:1054-1088`: Limit FVG memakai tepi luar FVG (paling agresif), belum ada opsi **50% CE (Consequent Encroachment)** atau **OTE (`0.618–0.786`)**.

---

## 5. Roadmap Pengembangan Terprioritas

### Fase P0 — Perbaikan Kritis (Akurasi & Anti-Repainting)
1. Perbaiki `f_htf_bias()` → `lookahead=barmerge.lookahead_on` di kedua skrip.
2. Perbaiki `f_htf_irl_fvg()` agar strictly non-repainting (candle HTF tertutup).
3. Implementasikan **True Break-Even** (`lp_sl := lp_entry` saat `TP1` tercapai).
4. Reset memori `last_bsmt_bar`/`last_ssmt_bar` per siklus saat SMT invalid (`bear_both`/`bull_both`).
5. Tambah pengecekan kesamaan timestamp simbol SMT (`comp_t == time`) untuk mencegah *phantom SMT*.
6. Tutup bug logika mayor: `c_narr = false` jika `na(dol_p)`, validasi `down_run_open`/`up_run_open` + doji, proteksi ERL candidate dari timpaan `int_swp`, filter `min_fvg_atr` + unmitigated FVG, tambah `not in_s` di `f_track_sess_erl`, validasi `sd_tp2 > sd_tp1`, guard TF `request.security`, dan rising-edge alert `daily_avoid`.
7. Ubah `sl_buf_ticks` menjadi buffer berbasis fraksi ATR / poin agar konsisten lintas broker.

### Fase P1 — Sinkronisasi 2 Indikator, Kalibrasi XAUUSD vs NASDAQ, & Position Sizing
1. **Preset Instrumen (`Auto` / `XAUUSD` / `NASDAQ` / `Custom`)** atau build otomatis dari `preset.yaml`:
   - **XAUUSD**: Sesi Asia/LDN/NY AM/LDN Close + marker `08:20` COMEX & `08:30` News, SMT `OANDA:XAGUSD`, ADR 85%.
   - **NASDAQ**: Sesi Index **`08:30–11:00 NY AM`** & **`13:30–16:00 NY PM`**, anchor **`09:30 NY Open`**, `Prev RTH H/L`, ICT Macros, SMT CFD real-time (`OANDA:SPX500USD` / `US500`), Asia KZ opsional off, ADR 95–100%.
2. **Gatekeeper Ringan di dalam `2.Trigger`**: Karena TradingView Free tidak mendukung komunikasi langsung antar-indikator secara nyaman, duplikasi filter KZ + Lunch/Rollover + S&D + ADR + HTF alignment (`D+4H+1H`) secara hemat (`<= 6 request.security`) di dalam `2.Trigger` agar sinyal tidak pernah muncul saat `AVOID`.
3. **Sinkronisasi sesi & lane label kanan**: Input sesi sama di kedua skrip, lane horizontal terpisah (`2.Trigger: 6..40 bar`, `1.Compass: 48..75 bar`).
4. **Modul Position Sizing Funded** di `2.Trigger`: Input Modal (`$`), Risk per Trade (`%`), batas Daily Drawdown (`%`), output otomatis ukuran **Lot / Kontrak** dan nilai risiko dolar di panel.
5. **Upgrade ICT terpilih**: Opsi Limit Entry `50% FVG CE` / `OTE`, proteksi rintangan DOL `< min_rr`, serta flag opsional *displacement* pada candle MSS.

### Fase P2 — Refactoring Arsitektur, Build Pipeline, & Backtest Kuantitatif
1. **Refactor `trigger_position.pine` dengan Pine v6 UDT + `method`**: Ringkas ~650 baris duplikasi BUY/SELL dan 8× blok cleanup ke tipe `CandidateState`, `PendingSetup`, `ActivePlan`.
2. **Automasi `scripts/build_pairs.py` + `scripts/lint_pine.py`**: 1 sumber di `core/` + konfigurasi `pairs/<pair>/preset.yaml` → otomatis menghasilkan 4 file siap paste tanpa *drift*.
3. **Mirror `strategy()` di `backtest/`**: Uji empiris terpisah untuk XAUUSD dan NASDAQ (Profit Factor, Max Drawdown, Expectancy, Win Rate per Rank S/A/B/C, perbandingan `FVG edge` vs `CE`, dan dampak filter `S&D Asia` / `ADR`).
