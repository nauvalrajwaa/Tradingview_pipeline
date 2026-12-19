# TradingView Pipeline — ICT + GxT Triad SMT (XAUUSD & NASDAQ)

Pipeline pengembangan indikator **TradingView Pine Script v6** berbasis metode **ICT** + **GxT Triad SMT** yang dirancang khusus untuk:
- **Disiplin eksekusi berbasis aturan baku** (proteksi akun Funded; *position sizing* diatur di luar skrip),
- **Batasan akun TradingView Free** (**maksimal 2 indikator per chart**), dan
- **Dua instrumen utama**: **XAUUSD (Gold)** dan **NASDAQ (`US100` / `NAS100` / `NQ`)**.

## Arsitektur 2-Indikator (TradingView Free Tier)

| Slot Chart | Indikator | Peran | Versi & Budget |
| :--- | :--- | :--- | :--- |
| **Slot 1** | **Funded Compass (`1.Compass`)** | Gatekeeper harian (`AVOID`/`CAUTION`/`Off`), Kill Zones (`Asia`/`LDN`/`NY AM`/`LDN Close`/`NY PM`), Silver Bullet, ICT Macros, ADR, PO3 (`TDO` + `08:20`/`08:30`/`09:30` Open), `NWOG`/`NDOG`, HTF Bias (`D/4H/1H`), Seek & Destroy, ERL (`PWH/L`, `PDH/L`, Session H/L, `Prev RTH H/L`) | **v3** (`5/40` `request.security`, lane kanan `48+`) |
| **Slot 2** | **Funded Trigger (`2.Trigger`)** | Gatekeeper terpadu (`Hard Block`/`Soft Warning`/`Off`), Multi-TF Bias (`1H`/`4H+1H`/`D+4H+1H`/`Custom`), HTF IRL FVG non-repainting, Sweep/Turtle Soup/IRL Tap, Anti-Run, `tCISD`/`iFVG`, Mandatory `MSS`, **GxT Triad SMT** (`SSMT` + `Close Proximity` + `SMT Break Reversal` + `Strength Switch / SS PSP`), Entry (`FVG Edge`/`50% CE`/`OTE 0.65`), ATR/Point SL Buffer, True Break-Even, Hybrid TP (`DOL + StdDev`) | **v6.0** (`8/40` `request.security`, lane kanan `6..40`) |

## Struktur Repositori

```text
Tradingview_pipeline/
├── core/                         # Single Source of Truth (Pine v6 kanonik)
│   ├── compass_map.pine          # Funded Compass v3 (26 @preset keys)
│   └── trigger_position.pine     # Funded Trigger v6.0 (48 @preset keys, UDT refactored)
├── pairs/
│   ├── xauusd/                   # Pair 1: Gold (XAUUSD — Pair/Triad SMT, COMEX 08:20)
│   │   ├── README.md
│   │   ├── preset.yaml
│   │   ├── 01_compass_xauusd.pine   # Siap copy-paste (auto-generated)
│   │   └── 02_trigger_xauusd.pine   # Siap copy-paste (auto-generated)
│   └── nasdaq/                   # Pair 2: NASDAQ (US100/NAS100 — Index KZ, GxT Triad SMT)
│       ├── README.md
│       ├── preset.yaml
│       ├── 01_compass_nasdaq.pine   # Siap copy-paste (auto-generated)
│       └── 02_trigger_nasdaq.pine   # Siap copy-paste (auto-generated)
├── backtest/
│   ├── README.md
│   └── strategy_mirror.pine      # Mirror strategy() untuk TradingView Strategy Tester
├── scripts/
│   ├── README.md
│   ├── build_pairs.py            # Build otomatis core/ + preset.yaml -> pairs/*/*.pine
│   └── lint_pine.py              # Linter statis Pine v6 + cek konsistensi pair/Free-tier
└── docs/
    ├── 01_trading_playbook.md    # SOP / "Cara Bermain" ICT
    ├── 02_audit_and_evaluation.md# Audit awal v2/v5.3
    ├── 03_xauusd_vs_nasdaq_guide.md # Panduan kalibrasi XAUUSD vs NASDAQ
    └── 04_revision_plan.md       # Rencana revisi R0–R4 (selesai diimplementasikan)
```

## Cara Pakai di TradingView Free

1. Pilih folder pair Anda:
   - **Gold (XAUUSD)**: `pairs/xauusd/`
   - **NASDAQ (`US100`/`NAS100`)**: `pairs/nasdaq/`
2. Copy-paste `01_compass_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 1, Panel Top Right).
3. Copy-paste `02_trigger_<pair>.pine` ke TradingView Pine Editor → **Add to chart** (Slot 2, Panel Bottom Right).
4. Jika Anda memakai broker selain `OANDA` (mis. `PEPPERSTONE` atau `CAPITALCOM`), cukup ganti input simbol pembanding di UI TradingView atau ubah `pairs/<pair>/preset.yaml` lalu jalankan rebuild.

## Workflow Pengembangan Lokal (Pipeline)

```bash
# 1. Edit logika inti hanya di core/ atau ubah default parameter di pairs/<pair>/preset.yaml
# 2. Bangun ulang keempat bundle siap copy-paste:
python3 scripts/build_pairs.py

# 3. Jalankan linter statis Pine v6 & cek konsistensi XAUUSD/NASDAQ:
python3 scripts/lint_pine.py
```
