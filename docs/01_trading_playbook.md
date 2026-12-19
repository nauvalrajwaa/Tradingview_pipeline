# Playbook Trading ICT ("Cara Bermain") — Reverse-Engineered dari Kedua Skrip

Dokumen ini memetakan secara persis aturan main (*Standard Operating Procedure*) yang tertanam di `core/compass_map.pine` (**Funded Compass v2**) dan `core/trigger_position.pine` (**Funded Trigger v5.3**).

---

## 1. Filosofi Sistem & Pembagian Peran (2 Slot TradingView Free)

Sistem Anda adalah **ICT Rule-Based Mechanical Execution** dengan fokus **proteksi akun Funded** (mencegah *overtrading*, hari *Seek & Destroy*, *chasing* saat ADR sudah habis, dan entri tanpa konfirmasi struktur).

```text
[SLOT 1: 1.Compass (Gatekeeper & Peta Makro)]
   └─ Boleh trading hari ini? (Daily AVOID / CAUTION)
   └─ Sedang di Kill Zone aktif? (Asia / LDN / NY AM / LDN Close / Silver Bullet)
   └─ Ke mana HTF Bias (D / 4H / 1H), posisi terhadap TDO (PO3), & ERL terdekat?
            │
            ▼ (Saat ini masih manual dicek mata oleh trader)
[SLOT 2: 2.Trigger (Mesin Eksekusi LTF <= M30)]
   └─ Kunci arah sesuai HTF Bias (default 1H)
   └─ Tunggu Trigger: ERL Sweep > Int Liq Sweep > HTF IRL Tap (FVG >= H1)
   └─ Filter Anti-Run: Turtle Soup atau Reclaim + Displacement (<= 3 bar)
   └─ Pantau Early Confirmation: tCISD dan/atau iFVG
   └─ WAJIB LTF MSS (close tembus swing pivot 3/2 dalam <= 18 bar)
   └─ Scoring 5 Pilar -> Rank S (5/5), A (4/5), B (3/5), C (2/5) (default tampil >= Rank A)
   └─ Filter R:R minimal 1:2 ke TP1 -> Render Trade Plan (ENTRY, SL, TP1, TP2)
```

---

## 2. Layer 1 — Gatekeeper & Peta Makro (`1.Compass`)

### A. Filter Proteksi Harian (`Daily AVOID` — Stop Trading Total)
Prioritas evaluasi pada `core/compass_map.pine:301-324`:

1. **Red Folder News (Manual)** (`manual_news_avd`, `:8`) — Kunci `AVOID` manual untuk hari CPI / NFP / FOMC.
2. **Seek & Destroy PDH + PDL** (`avoid_sd_pd`, `:287`) — Hari ini sudah menyapu kedua sisi *Previous Day High* dan *Previous Day Low*.
3. **Seek & Destroy Asia H + L** (`avoid_sd_asia`, `:288`) — Setelah sesi Asia selesai di hari trading yang sama (`td_key`, anchor 18:00 NY), harga sudah menyapu kedua sisi Asia High dan Asia Low.
4. **ADR Exhausted** (`adr_avoid_pct = 85%`, `:286`) — Rentang harga hari ini sudah mencapai `>= 85%` dari rata-rata 14 hari (`ADR 14D`).
5. **Jumat Sore** (`avoid_fri_pm`, `:289`) — Hari Jumat mulai pukul `11:00 NY` ke atas.

### B. Filter Peringatan (`Daily CAUTION` — Boleh Trading dengan Hati-Hati)
1. **Post-Expansion Day** (`prev_exp_val >= 150% ADR`, `:290`) — Kemarin terjadi ekspansi besar sehingga hari ini rawan konsolidasi.
2. **Previous Inside Day** (`d_prev_in`, `:94, :319`) — Candle Daily kemarin berada sepenuhnya di dalam range 2 hari lalu.
3. **HTF Bias Konflik** (`htf_conflict`, `:295`) — Bias Daily berlawanan dengan 4H, atau Daily netral (`0`).

### C. Filter Waktu (`America/New_York`, Auto EST/EDT)
- **Zona Terlarang (`AVOID`)**:
  - **NY Lunch**: `12:00–13:30 NY` (`:123`)
  - **Rollover**: `16:00–18:00 NY` (`:124`)
- **Zona Aktif (`TRADE OK` / `TRADE (CAUTION)`)**:
  - **Asia KZ**: `20:00–00:00 NY` (`:21`)
  - **London KZ**: `02:00–05:00 NY` (`:23`)
  - **NY AM KZ**: `07:00–10:00 NY` (`:25`)
  - **London Close KZ**: `10:00–12:00 NY` (`:27`)
  - **Silver Bullet**: `03:00–04:00`, `10:00–11:00`, `14:00–15:00 NY` (`:118-120`)

### D. Model HTF Bias (`f_htf_bias`, TTrades / 2-Candle Sweep-Break)
Digunakan identik di `compass_map:68-91` dan `trigger_position:171-194`:
- Membandingkan candle HTF sebelumnya (`[1]`) terhadap dua candle sebelumnya (`[2]`):
  - **Sweep Low + Reclaim** (`l1 < l2 and c1 > l2`) → **Bullish (`+1`)**
  - **Sweep High + Reclaim** (`h1 > h2 and c1 < h2`) → **Bearish (`-1`)**
  - **Outside Bar (Sweep keduanya)** → ikut arah body candle `[1]` (`c1 >= o1 ? +1 : -1`)
  - **Break Close Above** (`c1 > h2`) → **Bullish (`+1`)**
  - **Break Close Below** (`c1 < l2`) → **Bearish (`-1`)**
  - **Inside Bar** → mempertahankan bias sebelumnya.

### E. PO3 (Power of 3) & External Liquidity (ERL)
- **TDO (`00:00 NY`)** (`:160-166`): Harga di bawah TDO dibaca sebagai zona diskon (*Buy PO3*), di atas TDO sebagai zona premium (*Sell PO3*).
- **ERL Aktif** (`:374-384`): Menampilkan garis `PWH/PWL`, `PDH/PDL`, `Asia H/L`, `LDN H/L`, `NY H/L` (default `active_only = true` → garis otomatis dihapus begitu tersapu agar chart bersih).

---

## 3. Layer 2 — Mesin Eksekusi LTF (`2.Trigger`)

Berjalan khusus pada timeframe eksekusi **`<= M30`** (default `max_ltf_in = "M30"`, idealnya M5/M15).

### Langkah 1 — Gate Arah (`dir_mode`)
- Default **`Auto (Ikuti HTF Bias)`** dengan acuan **`60m` (H1)** (`:11, :269, :275-285`): hanya mencari setup BUY saat `htf_bias == 1` dan hanya SELL saat `htf_bias == -1`.

### Langkah 2 — Deteksi Trigger Candidate (Prioritas 3 Tingkat, `:1440-1537`)
1. **ERL Sweep** (prioritas tertinggi): `PWH/L > PDH/L > NY H/L > LDN H/L > Asia H/L > Major Swing Pivot (15/15)`.
2. **Internal Liquidity Sweep**: Swing pivot LTF (`sw_len = 5` kiri/kanan, maksimal 2 level aktif per sisi).
3. **HTF IRL Tap** (jika tidak ada sweep aktif): Harga masuk ke zona **HTF FVG terdekat yang belum termitigasi** (default timeframe **`H1`**, bisa diubah ke `4H`/`Daily`, `:196-267`) tanpa menutup tembus sisi jauh FVG.

### Langkah 3 — Validasi Anti-Run (`:1539-1682`)
Untuk membedakan *liquidity sweep* (reversal) dari *liquidity run* (lanjutan tren):
- **Sweep Valid** jika salah satu terpenuhi dalam `max_reclaim_bars = 3` bar:
  - **Turtle Soup (`TS`)**: Di bar sweep yang sama, wick menembus level lalu close kembali masuk (`low < lvl and close > lvl` untuk BUY; default `req_disp_on_ts = false`), ATAU
  - **Reclaim + Displacement (`Swp+Disp`)**: Close kembali melewati level disertai **Displacement** (`body >= 0.65 * ATR(14)` ATAU membentuk LTF FVG baru ATAU langsung memicu `tCISD`).
- **Ditolak sebagai RUN** jika close menembus level lebih dari `1.2 * ATR(14)` (`run_atr_max`), atau melewati batas 3 bar tanpa validasi.
- **IRL Tap Valid** jika tidak menembus sisi jauh HTF FVG dan muncul **Displacement**.

### Langkah 4 — Menunggu MSS Wajib + Early Confirmation (`:1684-1938`)
Setelah trigger valid (`bull_pend` / `bear_pend` aktif), indikator menunggu maksimal **`max_wait_mss = 18` bar**:
- **Invalidasi saat menunggu**: Close menembus ekstrem SL mentah (`sl_raw`) sejauh `> 0.75 * run_atr_max * ATR` (`0.9 * ATR`), atau timeout > 18 bar.
- **Early Confirmation (opsional, menambah 1 pilar skor)**:
  - **`tCISD`** (*Change in State of Delivery*): Close menembus `open` dari rangkaian candle berlawanan terakhir sebelum sweep (`down_run_open` / `up_run_open`, `:657-673`).
  - **`iFVG`** (*Inversion FVG*): Close menembus sisi atas/bawah LTF FVG berlawanan yang usianya `<= 12` bar (`fvg_lookback`).
- **Syarat Wajib — LTF MSS**: Close menembus pivot swing lawan terbaru (`mss_left = 3, mss_right = 2`, dan level MSS otomatis diperketat bila muncul pivot lebih dekat setelah trigger).

### Langkah 5 — Sistem Scoring 5 Pilar & Ranking (`:1763-1769`)

| Pilar | Syarat | Sifat | Poin |
| :--- | :--- | :--- | :---: |
| **1. Trigger** | Sweep Valid (`ERL`/`Int`/`TS`) atau `HTF IRL Tap + Disp` | **Wajib** | +1 |
| **2. Struktur** | LTF **MSS** terkonfirmasi close | **Wajib** | +1 |
| **3. Narasi** | Alur `ERL->IRL`, `IRL->ERL`, atau `IRL->IRL` | Opsional | +1 |
| **4. Konfirmasi** | `tCISD` dan/atau `iFVG` | Opsional | +1 |
| **5. SMT** | Divergence aktif/dalam `12` bar di siklus `4H` / `1H` / `90m` (Quarterly Theory anchor 18:00 NY) vs `sym_comp` | Opsional | +1 |

- **Rank S (`5/5`)**: Semua 5 pilar terpenuhi (khusus Sweep; *IRL Tap tanpa sweep dibatasi maksimal Rank A* bila `cap_irl_tap_a = true`).
- **Rank A (`4/5`)**: Default batas minimal yang ditampilkan (`min_rank_in = "A (Min 4/5)"`).
- **Rank B (`3/5`)** & **Rank C (`2/5`)**: Disembunyikan secara default.

### Langkah 6 — Penentuan Entry, SL, Target TP Hybrid & Filter R:R (`:1004-1088`)
- **Model Entry** (default `Limit (Retest PD Array)`):
  - Prioritas default **`FVG Dulu (ICT 2022)`**: Tepi FVG displacement (`low`/`high` bar ke-3) → `tCISD` → `iFVG` → `MSS` → fallback `50% EQ (close + sl)/2`.
  - Alternatif: `Market (Close MSS)`.
- **Stop Loss**: Wick ekstrem terendah/tertinggi sejak sweep (`sl_raw`) ± `sl_buf_ticks` (default **`0` ticks**).
- **Target TP** (default `Hybrid (DOL + StdDev)`):
  - Menghitung proyeksi manipulasi leg (`leg_rng = |mss_lvl - sl_raw|`) ke **`-2.0 SD`** (`TP1`) dan **`-2.5 SD`** (`TP2`).
  - Membandingkan dengan **DOL (Draw on Liquidity)** terdekat (ERL belum tersapu atau HTF IRL berlawanan): jika DOL dekat SD1/SD2 (`±0.35 * leg_rng`), berada di antara SD1–SD2, berada sebelum SD1 dengan `R:R >= min_rr`, atau berada di luar SD2 dengan `R:R <= max_dol_rr (6.0)`, maka TP1/TP2 diselaraskan (*snap*) ke level DOL (`★`).
- **Filter R:R**: Setup ditolak jika `R:R` ke `TP1` (`rr_basis = "TP1"`) di bawah **`2.0` (`1:2`)**.

### Langkah 7 — Siklus Hidup Trade Plan (`:1302-1380`)
- `WAIT RETEST` → terisi (`FILLED ✓` + label `IN ✓`) jika wick menyentuh `lp_entry`; batal jika menyentuh `SL` lebih dulu, menyentuh `TP1` sebelum retest (`MISSED`), `htf_bias` berbalik arah (`INVALID (BIAS)`), atau kadaluarsa `> 30` bar (`EXPIRED`).
- `FILLED ✓` → `TP1 HIT (BE)` saat menyentuh `TP1` → selesai di `HIT TP2 ✓` atau `BE / SL`.
- Secara default `auto_rm_inval = true` dan `auto_rm_tp2 = true` agar chart tetap bersih (atau aktifkan `keep_hist = true` untuk membekukan riwayat visual saat backtest).
