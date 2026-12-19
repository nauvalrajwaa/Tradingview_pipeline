# Rencana Revisi Menyeluruh — `Tradingview_pipeline` (v2/v5.3 → v3/v6)

> **Cakupan**: Menggabungkan seluruh perbaikan audit awal (P0–P2), optimasi mesin Entry/SL/TP (**tanpa position sizing** sesuai keputusan Anda — sizing tetap di luar skrip), kalibrasi khusus **NASDAQ vs XAUUSD**, sinkronisasi **2 indikator akun TradingView Free**, dan integrasi penuh konsep **GxT Triad SMT** (`SSMT`, `Close Proximity`, `SMT Break Reversal`, `Manipulation vs Deep Manipulation`, serta `Strength Switch / SS PSP`) dari materi `@utccommunity`.

---

## Ringkasan Target Arsitektur & Budget TradingView Free

| Parameter Limit TradingView Free | Target Setelah Revisi | Batas TV | Status |
| :--- | :--- | :---: | :---: |
| Jumlah indikator per chart | **2** (`1.Compass v3` + `2.Trigger v6`) | 2 | Aman |
| `request.security()` — `1.Compass` | **5** (`W`, `D`, `Bias D/4H/1H`) | 40 | Aman |
| `request.security()` — `2.Trigger` | **8** (`Bias D/4H/1H`, `HTF IRL`, `W`, `D`, `Comp1`, `Comp2`) | 40 | Aman |
| `plot()` count | **0** (hanya drawings + panel) | 64 | Aman |
| Batas gambar (`lines`/`labels`) | Ring-buffer SMT (maks 20) + cleanup ketat; statistik backtest lewat `strategy()` terpisah | 500 | Aman |
| Position Sizing | **Di luar skrip** (skrip fokus 100% ke aturan ICT, Entry, SL, TP1/TP2, & lifecycle) | — | Sesuai scope |

---

## Tahap R0 — Perbaikan Kritis Anti-Repainting & Bug Inti (`P0`)

**Tujuan**: Menjamin hasil historis = real-time (*zero repaint / zero double-lag*) dan menutup seluruh kebocoran skor palsu sebelum menambah fitur baru.

| ID | Target File | Masalah Saat Ini | Revisi yang Dilakukan |
| :---: | :--- | :--- | :--- |
| **R0.1** | `compass_map.pine`, `trigger_position.pine` | `f_htf_bias()` baca `[1]/[2]` tapi dipanggil `lookahead_off` → historis telat 2 bar, live telat 1 bar | Ubah ke `lookahead=barmerge.lookahead_on` + guard agar tidak memanggil TF lebih rendah dari TF chart |
| **R0.2** | `trigger_position.pine` | `f_htf_irl_fvg()` memakai `low/high/close` unclosed HTF bar → repainting real-time | Ubah evaluasi pembentukan & mitigasi FVG HTF agar strictly membaca candle HTF tertutup (`[1]`/`[3]` + `lookahead_on`) |
| **R0.3** | `trigger_position.pine` | `lp_status := "TP1 HIT (BE)"` tapi `lp_sl` tetap di SL awal (`-1R`) | **True Break-Even**: saat `TP1` tercapai, pindahkan `lp_sl := lp_entry` (+ opsi BE offset kecil) dan update garis & label SL → `BE` |
| **R0.4** | `trigger_position.pine` | `last_bsmt_bar`/`last_ssmt_bar` tidak di-reset saat SMT batal → Rank S palsu | Simpan status/timestamp per siklus (`4H`/`1H`/`90m`) dan reset ke `na` begitu siklus tersebut invalid total |
| **R0.5** | `trigger_position.pine` | `sym_comp` tanpa cek sinkronisasi timestamp (`gaps_off` forward-fill) → *phantom SMT* | Tarik `time` dari `sym_comp1`/`sym_comp2` dan wajibkan `comp_t == time` sebelum update state SMT/PSP |
| **R0.6** | `trigger_position.pine` | `f_resolve_narr_dol()` memberi poin Narasi `+1` walau `dol_p = na` | Set `narr_s := ""` dan `c_narr := false` jika `na(dol_p)`; persempit lookback `has_erl`/`has_irl` agar tidak bocor dari sweep lama |
| **R0.7** | `trigger_position.pine` | `down_run_open`/`up_run_open` basi (sudah ditembus sebelum sweep) & doji memutus run | Invalidasi run jika sudah ditembus sebelum sweep; abaikan doji (`close == open`) saat menghitung run beruntun |
| **R0.8** | `trigger_position.pine` | `int_swp` menimpa candidate `ERL` aktif; `f_track_sess_erl` lupa guard `not in_s` | Blokir `int_swp` menimpa `bc_act`/`sc_act` bertipe `"ERL"`; tambahkan `not in_s` di `f_track_sess_erl` agar sinkron dengan Compass |
| **R0.9** | `compass_map.pine` | `alertcondition(daily_avoid)` spam tiap bar; `htf_conflict` abaikan `bias_1h`; PO3 label abaikan Daily bias | Pakai *rising edge* (`daily_avoid and not daily_avoid[1]`), sertakan status `1H` secara konsisten, dan selaraskan label PO3 dengan konteks bias |

---

## Tahap R1 — Optimasi Mesin Entry, SL, TP & Lifecycle (`trigger_position.pine`)

**Tujuan**: Membuat titik Entry, SL, dan TP1/TP2 jauh lebih realistis untuk spread/volatilitas live (khususnya saat pembukaan `09:30 NY` NASDAQ dan sesi London/NY XAUUSD).

1. **SL Buffer Broker-Agnostik**:
   - Ganti input `sl_buf_ticks` menjadi pilihan mode **`ATR Fraction` (default: `0.15×ATR` XAUUSD / `0.12×ATR` NASDAQ)** atau **`Points`** agar konsisten lintas broker (`0.01`/`0.001`/`0.1`/`0.25`).
2. **Guard Max SL & Anti-Distorsi ATR `09:30 NY`**:
   - Tambah input opsional `max_sl_atr` (mis. `3.0×ATR`) untuk menyaring setup ber-SL raksasa akibat lonjakan candle pembukaan `09:30 NY`.
   - Gunakan `atr_eff = math.max(ta.atr(14), ta.atr(50) * 0.8)` (opsional aktif untuk NASDAQ) agar transisi pre-market → `09:30 NY` tidak mendistorsi `disp_atr_mult` & `run_atr_max`.
3. **Validasi FVG & Opsi Limit Entry Presisi**:
   - Filter ukuran minimum FVG (`min_fvg_atr = 0.15`) agar gap 1 tick tidak menimpa FVG valid.
   - Cek **unmitigated FVG** sebelum dijadikan level Limit Entry.
   - Tambah opsi level entry FVG: **`Outer Edge`**, **`50% CE` (*Consequent Encroachment*)**, atau **`OTE (0.618–0.705)`**.
   - Tambah opsi **Displacement Wajib pada MSS** (opsional `req_mss_disp`) agar close 1 tick tipis tidak dihitung MSS valid.
4. **Upgrade Hybrid TP (`DOL + StdDev`)**:
   - Validasi `sd_tp2 > sd_tp1` dan sinkronkan label `TP2` pada cabang `near_sd1`.
   - **Guard Rintangan DOL (`< min_rr`)**: jika ada DOL lawan HTF yang lebih dekat dari `SD1` tetapi `R:R`-nya di bawah `min_rr`, beri pilihan: **`Skip Setup`** (ketat/Funded) atau **`Warn (DOL Obstacle)`** (tidak diam-diam melompati DOL seperti sekarang).
   - Opsi **Cap TP terhadap sisa ADR** agar proyeksi `-2.0/-2.5 SD` dari leg besar tidak menaruh target di luar jangkauan realistis harian.
5. **Proteksi Plan Aktif & Session-Aware Expiry**:
   - Tambah opsi **`Protect Active Trade`**: jangan timpa plan yang sedang `FILLED ✓` / `TP1 HIT (BE)` dengan sinyal baru sebelum selesai.
   - Tambah opsi **auto-cancel `WAIT RETEST`** saat memasuki `NY Lunch`, `Rollover`, atau pergantian sesi Kill Zone.
   - Samakan rumus `min_dist` antara Panel Live (`Est. RANK`) dan eksekusi MSS agar estimasi tidak berubah mendadak saat bar close.

---

## Tahap R2 — Mesin GxT Triad SMT (`SSMT` + `SMT Break Reversal` + `Strength Switch`)

**Tujuan**: Mengganti mesin SMT 2-aset lama dengan mesin **GxT Triad SMT** sesuai persis materi `@utccommunity` (`#gxt`), dengan tetap mendukung mode **Pair (2 aset)** bila diinginkan (mis. untuk XAUUSD).

### Arsitektur Data Triad (3 Aset Berkorelasi)
- **Preset NASDAQ (Triad Default — Real-time CFD Free-Tier Safe)**:
  - Chart: `NAS100` / `US100` (mis. `OANDA:NAS100USD`)
  - `Comp1`: `SPX500` / `US500` (mis. `OANDA:SPX500USD`)
  - `Comp2`: `US30` / `DJ30` (mis. `OANDA:US30USD`)
- **Preset XAUUSD (Fleksibel)**:
  - Default **Pair 2-Aset**: `XAUUSD` + `XAGUSD`, atau opsional **Triad**: `XAUUSD` + `XAGUSD` + `-DXY` (`inv_comp2 = true`, diproteksi timestamp parity).

### Aturan Mekanis Exact yang Akan Diimplementasikan (Per Siklus `4H` / `1H` / `90m`)
1. **Auto-Role Triad (`Leading` / `Middle` / `Lagging`)**:
   - Menilai posisi relatif ketiga aset terhadap range siklus sebelumnya (`pq_h`, `pq_l`): aset relatif tertinggi = `Leading`, tengah = `Middle`, relatif terendah = `Lagging`.
2. **Deteksi *Close Proximity SMT*** (`smt_prox_pct`, mis. `<= 20%` range kuarter / `<= 0.35×ATR`):
   - Ketika SMT pertama terbentuk (1 aset sweep, Middle sangat mepet ke *Relevant H/L*), status ditandai **`SMT (CLOSE PROX - WAIT)`** — **belum** otomatis memberi skor `+1` penuh jika filter *Close Proximity* aktif (mencegah entry prematur di SMT pertama).
3. **Jalur Validasi 1 — `Lagging Manipulation` vs `Deep Manipulation`** (Video 2):
   - Pada aset yang menyapu ekstrem (`Lagging` utk Bullish / `Leading` utk Bearish):
     - **Manipulation (Wick Sweep + Close Reclaim)**: `low < pq_l and close >= pq_l` (bullish) / `high > pq_h and close <= pq_h` (bearish) → **VALID LANGSUNG (`SMT MANIP ✓`)**, *tidak perlu tunggu `SMT Break` atau `Strength Switch`*.
     - **Deep Manipulation (Body Close Tembus)**: `close < pq_l` (bullish) / `close > pq_h` (bearish) → **WAJIB konfirmasi tambahan** lewat Jalur 2 (`Strength Switch`) atau Jalur 3 (`SMT Break Reversal`).
4. **Jalur Validasi 2 — `Strength Switch (SS PSP)`** (Video 2):
   - **Bar N (`SS PSP`)**: Pada candle yang sama, aset `Lagging` close **bullish** sementara `Leading` close **bearish** (untuk bullish reversal; kebalikannya untuk bearish reversal).
   - **Bar N+1 (`Strength Switch`)**: Aset `Leading` menyapu `low[1]` candle bar N untuk menyelaraskan diri, **sedangkan** `Lagging` **TIDAK** menyapu `low[1]` (untuk bearish: `Lagging` menyapu `high[1]`, `Leading` tidak menyapu `high[1]`).
   - Hasil: Status naik menjadi **`SS ✓ (Strength Switch)`** → konfirmasi reversal valid, **tidak perlu lagi tunggu `SMT Break`**.
5. **Jalur Validasi 3 — `SMT Break Reversal` (Triad 2-vs-1)** (Video 1):
   - Ketika aset `Middle` yang tadinya *Close Proximity* ikut menyapu *Relevant H/L* (**2 aset sudah sweep**), **sementara 1 aset lawan (`Lagging` utk bearish / `Leading` utk bullish) TETAP menahan *Relevant H/L***:
   - Alih-alih menghapus SMT sebagai gagal (bug skrip lama), sistem menandai **`SMT BREAK ✓`** sebagai **trigger reversal valid**!
6. **Invalidasi Total (`SMT FAIL`)**:
   - Hanya jika **seluruh 3 aset** menembus *Relevant H/L* (pada mode Triad) atau kedua aset menembus (pada mode Pair 2-aset) → SMT batal total & memori timestamp siklus di-reset ke `na`.
7. **Visual & Panel Ringkas**:
   - Label chart informatif: `SMT 90m`, `SMT BRK 90m`, `SS PSP 90m`, dan baris `5. SMT` di panel menampilkan status triad jelas (mis. `✓ SS (90m)` / `✓ SMT BRK (1H)` / `… Close Prox`).
   - Ring-buffer maksimal 20 pasang garis/label SMT historis agar tidak pernah menabrak batas `500` objek TradingView.

---

## Tahap R3 — Kalibrasi XAUUSD vs NASDAQ & Sinkronisasi `1.Compass` ↔ `2.Trigger`

**Tujuan**: Menyelaraskan kedua indikator agar satu suara dan benar-benar adaptif terhadap karakter XAUUSD vs NASDAQ.

1. **Sinkronisasi Gatekeeper ke `2.Trigger`**:
   - Menambahkan **Gatekeeper Ringan** (Kill Zone aktif, `NY Lunch`, `Rollover`, `Daily AVOID`: News manual, S&D, ADR, Fri PM) langsung di dalam `2.Trigger` dengan toggle `enforce_compass_gate = true` → sinyal & Trade Plan **diblokir otomatis saat `AVOID` / di luar Kill Zone**.
   - Menambahkan opsi **HTF Bias Mode**: `1H Only`, **`4H + 1H Aligned`**, atau **`D + 4H + 1H Aligned`** agar selaras dengan `1.Compass`.
   - Mengekspos input jam sesi yang identik di kedua skrip (menghapus hardcode `"2000-0000"`, `"0200-0500"`, `"0700-1000"` di `2.Trigger`).
   - Menyelaraskan timing sweep `PWH/L` & `PDH/L` (`barstate.isconfirmed`) dan memisahkan jalur label sisi kanan (`2.Trigger: 6–40 bar`, `1.Compass: 48–75 bar`) agar tidak pernah bertumpuk.
2. **Kalibrasi Khusus NASDAQ (`pairs/nasdaq/`)**:
   - **Kill Zones Index**: `NY AM Index (08:30–11:00 NY)` + `NY PM Index (13:30–16:00 NY)` (+ tracking `NY PM H/L`), `London (02:00–05:00)` opsional, **`Asia KZ` non-eksekusi** (tetap melacak `Asia H/L` sebagai ERL).
   - **Anchor & Likuiditas Indeks**: garis **`08:30 NY Open`**, **`09:30 NY Equity Open`**, **`Prev RTH H/L (09:30–16:00 NY)`**, **`NWOG/NDOG`**, dan shading/marker tipis **ICT Macros** (`09:50–10:10`, `10:50–11:10`, `13:50–14:10`, `15:15–15:45 NY`).
   - **Daily Filter Adaptif NASDAQ**: `ADR AVOID` default `100%` (atau mode `CAUTION`), `S&D Asia` default `CAUTION` (bukan `AVOID` keras), `Fri PM` mulai `12:00 NY`.
   - **Triad SMT Default**: `NAS100` + `SPX500` + `US30` (CFD real-time satu broker).
3. **Kalibrasi Khusus XAUUSD (`pairs/xauusd/`)**:
   - Mempertahankan sesi emas (`Asia 20:00–00:00`, `London 02:00–05:00`, `NY AM 07:00–10:00`, `LDN Close 10:00–12:00`) + marker **`08:20 NY (COMEX Open)`** & **`08:30 NY (US News)`**.
   - `ADR AVOID = 85%`, `Fri PM >= 11:00 NY`, `S&D Asia` dengan filter lebar Asia minimum / opsi `CAUTION`.
   - SMT default `XAGUSD` (mode Pair 2-aset) dengan opsi aktifkan Triad `-DXY`.

---

## Tahap R4 — Refactoring Kode, Build Pipeline Otomatis, & Backtest Mirror (`P2`)

**Tujuan**: Menjaga kode bersih, mudah dirawat, bebas duplikasi, dan dapat diuji secara kuantitatif.

1. **Refactor Pine v6 dengan UDT + `method`** di `core/trigger_position.pine`:
   - Merangkum ~650 baris duplikasi BUY/SELL dan 8× blok cleanup berulang menjadi tipe `CandidateState`, `PendingSetup`, `ActivePlan`, dan `TriadCycleState`.
2. **Build & Static Lint Pipeline (`scripts/`)**:
   - `scripts/build_pairs.py`: membaca `core/compass_map.pine` & `core/trigger_position.pine` + `pairs/<pair>/preset.yaml` → otomatis menghasilkan 4 file siap copy-paste di `pairs/xauusd/` dan `pairs/nasdaq/` (judul indikator jelas: `[XAU] 1.Compass`, `[XAU] 2.Trigger`, `[NQ] 1.Compass`, `[NQ] 2.Trigger`).
   - `scripts/lint_pine.py`: cek otomatis jumlah `request.security` (`<= 40`), larangan `lookahead_off` pada `f_htf_bias`, larangan `XAGUSD` bocor ke bundle NASDAQ, dan sinkronisasi sesi.
3. **Backtest Mirror (`backtest/strategy_mirror.pine`)**:
   - Skrip `strategy()` terpisah (dipakai khusus di Strategy Tester, bukan di chart live) dengan komisi/spread realistis, partial TP1 + true BE, untuk mengukur Win Rate, Profit Factor, Expectancy, dan Max DD per pair (`XAUUSD` vs `NASDAQ`) serta membandingkan efektivitas `Rank S/A/B`, `SMT Break`, `Strength Switch`, dan `FVG Edge` vs `50% CE`.

---

## Verifikasi Sebelum Selesai Setiap Tahap

1. **Static Lint & Build Check**: `python3 scripts/build_pairs.py` + `python3 scripts/lint_pine.py` + validasi YAML `preset.yaml`.
2. **Compile Check di TradingView Pine Editor (v6)**: Pastikan 0 error & 0 warning pada keempat file bundle (`XAUUSD` & `NASDAQ`).
3. **Sanity Check Visual & Replay**:
   - Bar Replay pada 1 minggu data **XAUUSD** (London/NY) & **NASDAQ** (`09:30 NY` & `13:30 NY`): pastikan tidak ada repaint setelah refresh, BE benar-benar geser saat TP1, tidak ada sinyal muncul di jam `AVOID`/Lunch, serta `SMT Break` dan `SS PSP` terdeteksi sesuai contoh video `@utccommunity`.

---

## Pertanyaan Konfirmasi Sebelum Eksekusi (Mohon 3 Jawaban Singkat)

1. **Broker/Ticker TradingView utama Anda** untuk **XAUUSD** dan **NASDAQ** (mis. `OANDA`, `PEPPERSTONE`, `CAPITALCOM`, `EIGHTCAP`, atau lainnya) — agar default simbol Triad CFD real-time (`NAS100` + `SPX500` + `US30` dan `XAUUSD` + `XAGUSD`) langsung tepat?
2. **Untuk XAUUSD**, Anda ingin memakai **mode 2-aset (`XAUUSD` + `XAGUSD`)** atau **Triad 3-aset (`XAUUSD` + `XAGUSD` + inverted `DXY`)**?
3. **Untuk Gatekeeper di `2.Trigger`**, apakah Anda ingin mode **Hard Block** (sinyal & plan benar-benar tidak muncul saat `AVOID`/di luar Kill Zone) atau **Soft Warning** (tetap tampil tapi ditandai peringatan `OUTSIDE KZ / AVOID`)? *(Rekomendasi Funded: **Hard Block** dengan tombol toggle untuk backtest.)*
