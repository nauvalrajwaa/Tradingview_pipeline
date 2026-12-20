#!/usr/bin/env python3
"""Multi-chunk TradingView Strategy Tester (.xlsx) merger & quantitative analyzer.

Reads one or more TradingView Strategy Tester `.xlsx` exports (e.g., split 2-month
chunks from TradingView Essential), merges and deduplicates overlapping setups,
reconstructs per-setup trades from partial exit legs (TP1 + TP2/BE/SL), evaluates
MFE/MAE, holding duration, 3-session/Rank/SMT/Narrative/Entry-source breakdowns,
friction stress tests, and in-sample TP2/partial sensitivity tables.

Uses Python 3 standard library only (zero external dependencies).
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import datetime as dt
import logging
import math
from pathlib import Path
import re
from statistics import mean, median
from typing import Any
import xml.etree.ElementTree as ET
import zipfile

LOGGER = logging.getLogger("analyze_backtest")

XL_NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
MAIN_TAG = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL_ATTR = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
COL_RE = re.compile(r"([A-Z]+)")


@dataclass(frozen=True)
class LegRecord:
    """One closed leg row from TradingView Strategy Tester's `Trades` sheet."""

    source_file: str
    trade_num: int
    direction: str  # "BUY" | "SELL"
    entry_dt: dt.datetime
    exit_dt: dt.datetime
    entry_signal: str
    exit_signal: str
    entry_price: float
    exit_price: float
    qty: float
    notional: float
    net_pnl_usd: float
    commission_usd: float
    mfe_usd: float
    mae_usd: float
    duration_bars: int


@dataclass(frozen=True)
class SetupTrade:
    """Per-setup trade reconstructed by grouping partial exit legs on one entry."""

    setup_id: int
    source_file: str
    entry_dt: dt.datetime
    exit_dt: dt.datetime
    direction: str
    rank: str
    sess_detail: str
    sess_major: str
    smt: str
    narrative: str
    entry_src: str
    plan_r1: float
    plan_r2: float
    entry_price: float
    total_qty: float
    risk_usd: float
    net_pnl_usd: float
    net_r: float
    tp1_pnl_usd: float
    runner_pnl_usd: float
    peak_mfe_r: float
    max_mae_r: float
    tp1_bars: int | None
    final_bars: int
    outcome: str  # "TP1+TP2" | "TP1+BE" | "TP1+SL" | "TP1_FULL" | "BE" | "SL" | "OTHER"
    legs: tuple[LegRecord, ...]
    mss_tf: str = ""
    sweep_src: str = ""
    was_upgraded: bool = False
    liq_ctx: str = ""


def col_ref_to_idx(ref: str) -> int:
    """Convert an Excel cell coordinate like `AB12` into a 0-based column index."""
    match = COL_RE.match(ref)
    if match is None:
        raise ValueError(f"Invalid Excel cell ref: {ref!r}")
    idx = 0
    for ch in match.group(1):
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1


def parse_excel_datetime(raw: Any) -> dt.datetime:
    """Convert an Excel serial date float or ISO/string timestamp to `datetime`."""
    if isinstance(raw, (int, float)):
        return dt.datetime(1899, 12, 30) + dt.timedelta(days=float(raw))
    text = str(raw).strip()
    try:
        serial = float(text)
        return dt.datetime(1899, 12, 30) + dt.timedelta(days=serial)
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y/%m/%d %H:%M"):
        try:
            return dt.datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise ValueError(f"Unrecognized TradingView timestamp: {raw!r}")


def parse_float(val: Any, default: float = 0.0) -> float:
    """Parse numeric cell content safely."""
    if val is None or val == "":
        return default
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def read_xlsx_sheets(xlsx_path: Path) -> dict[str, list[list[Any]]]:
    """Read all worksheets of an `.xlsx` workbook using only Python stdlib."""
    sheets: dict[str, list[list[Any]]] = {}
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sst_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sst_root.findall("m:si", XL_NS):
                shared_strings.append(
                    "".join(t.text or "" for t in si.iter(f"{MAIN_TAG}t"))
                )

        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels_root}

        for sheet_el in wb_root.findall(".//m:sheet", XL_NS):
            name = sheet_el.attrib["name"]
            rid = sheet_el.attrib[REL_ATTR]
            target = rel_map[rid].lstrip("/")
            if not target.startswith("xl/"):
                target = f"xl/{target}"
            s_root = ET.fromstring(zf.read(target))
            rows: list[list[Any]] = []
            for row_el in s_root.findall(".//m:sheetData/m:row", XL_NS):
                row_vals: dict[int, Any] = {}
                for cell in row_el.findall("m:c", XL_NS):
                    c_idx = col_ref_to_idx(cell.attrib["r"])
                    c_type = cell.attrib.get("t", "")
                    v_el = cell.find("m:v", XL_NS)
                    if c_type == "s" and v_el is not None and v_el.text is not None:
                        val: Any = shared_strings[int(v_el.text)]
                    elif c_type == "inlineStr":
                        val = "".join(t.text or "" for t in cell.iter(f"{MAIN_TAG}t"))
                    elif v_el is not None:
                        val = v_el.text
                    else:
                        val = None
                    row_vals[c_idx] = val
                if row_vals:
                    width = max(row_vals) + 1
                    rows.append([row_vals.get(i) for i in range(width)])
            sheets[name] = rows
    return sheets


def parse_properties(rows: list[list[Any]]) -> dict[str, str]:
    """Convert TradingView `Properties` sheet rows into a `name -> value` mapping."""
    props: dict[str, str] = {}
    for row in rows[1:]:
        if len(row) >= 2 and row[0] is not None:
            props[str(row[0]).strip()] = "" if row[1] is None else str(row[1]).strip()
    return props


def infer_major_session(sess_detail: str) -> str:
    """Collapse a detailed session tag (`NY-AM`, `LDN/SB`, `ASIA`) into 3 sessions."""
    up = sess_detail.upper()
    if up.startswith("ASIA"):
        return "ASIA"
    if up.startswith("LDN"):
        return "LDN"
    return "NY"


def parse_signal_comment(
    signal: str,
) -> tuple[str, str, str, str, str, str, float, float, str, str, bool, str]:
    """Parse structured `DIR|RANK|SESS|SMT|NARR|ENT|R1:x|R2:y[|MTF:...|SW:...|UPG:...|LIQ:...]` entry comments."""
    parts = [p.strip() for p in signal.split("|")]
    if len(parts) >= 8:
        direction = parts[0]
        rank = parts[1]
        sess_detail = parts[2]
        smt = parts[3]
        narrative = parts[4]
        entry_src = parts[5]
        r1 = parse_float(parts[6].replace("R1:", ""), 0.0)
        r2 = parse_float(parts[7].replace("R2:", ""), 0.0)
        mss_tf = ""
        sweep_src = ""
        was_upgraded = False
        liq_ctx = ""
        if len(parts) >= 11:
            mss_tf = parts[8].removeprefix("MTF:").strip()
            sweep_src = parts[9].removeprefix("SW:").strip()
            was_upgraded = parts[10].removeprefix("UPG:").strip() == "1"
        if len(parts) >= 12:
            liq_ctx = parts[11].removeprefix("LIQ:").strip()
        return (
            direction,
            rank,
            sess_detail,
            smt,
            narrative,
            entry_src,
            r1,
            r2,
            mss_tf,
            sweep_src,
            was_upgraded,
            liq_ctx,
        )
    return "UNKNOWN", "?", "UNKNOWN", "NONE", "NO_NARR", "UNK", 0.0, 0.0, "", "", False, ""


def extract_legs(xlsx_path: Path) -> tuple[list[LegRecord], dict[str, str]]:
    """Parse `Trades` and `Properties` from one TradingView `.xlsx` export."""
    sheets = read_xlsx_sheets(xlsx_path)
    props = parse_properties(sheets.get("Properties", []))

    trades_sheet_name = next(
        (k for k in sheets if k.lower() in ("trades", "list of trades")), None
    )
    if trades_sheet_name is None:
        raise ValueError(f"Missing 'Trades' worksheet in {xlsx_path}")

    rows = sheets[trades_sheet_name]
    if len(rows) < 2:
        return [], props

    headers = [str(h).strip().lower() if h is not None else "" for h in rows[0]]
    col_map: dict[str, int] = {h: i for i, h in enumerate(headers)}

    def get_col(row: list[Any], *candidates: str) -> Any:
        for cand in candidates:
            for key, idx in col_map.items():
                if cand in key and idx < len(row):
                    return row[idx]
        return None

    grouped_raw: dict[int, dict[str, list[Any]]] = defaultdict(dict)
    for row in rows[1:]:
        t_num_raw = get_col(row, "trade #", "trade number")
        t_type = str(get_col(row, "type") or "").strip().lower()
        if t_num_raw is None or not t_type:
            continue
        t_num = int(float(t_num_raw))
        if t_type.startswith("entry"):
            grouped_raw[t_num]["entry"] = row
        elif t_type.startswith("exit"):
            grouped_raw[t_num]["exit"] = row

    legs: list[LegRecord] = []
    for t_num in sorted(grouped_raw):
        pair = grouped_raw[t_num]
        if "entry" not in pair or "exit" not in pair:
            continue
        ent_r = pair["entry"]
        ext_r = pair["exit"]
        exit_date_raw = get_col(ext_r, "date")
        exit_sig_raw = str(get_col(ext_r, "signal") or "").strip()
        if (
            exit_date_raw is None
            or str(exit_date_raw).strip().lower() == "open"
            or exit_sig_raw.lower() == "open"
        ):
            LOGGER.warning(
                "Skipping unclosed 'Open' leg #%d in %s (chunk boundary)",
                t_num,
                xlsx_path.name,
            )
            continue
        t_type = str(get_col(ent_r, "type") or "").lower()
        direction = "BUY" if "long" in t_type else "SELL"

        legs.append(
            LegRecord(
                source_file=xlsx_path.name,
                trade_num=t_num,
                direction=direction,
                entry_dt=parse_excel_datetime(get_col(ent_r, "date")),
                exit_dt=parse_excel_datetime(exit_date_raw),
                entry_signal=str(get_col(ent_r, "signal") or "").strip(),
                exit_signal=exit_sig_raw,
                entry_price=parse_float(get_col(ent_r, "price")),
                exit_price=parse_float(get_col(ext_r, "price")),
                qty=parse_float(get_col(ent_r, "size (qty)", "contracts")),
                notional=parse_float(get_col(ent_r, "size (value)", "position size")),
                net_pnl_usd=parse_float(get_col(ext_r, "net p&l usd", "net pnl usd", "profit usd")),
                commission_usd=parse_float(get_col(ext_r, "commission")),
                mfe_usd=parse_float(get_col(ext_r, "favorable excursion usd", "run-up usd")),
                mae_usd=parse_float(get_col(ext_r, "adverse excursion usd", "drawdown usd")),
                duration_bars=int(round(parse_float(get_col(ext_r, "duration")))),
            )
        )

    return legs, props


def build_setups(
    all_legs: list[LegRecord],
    risk_usd_default: float = 100.0,
) -> tuple[list[SetupTrade], int]:
    """Group partial legs into unique per-setup trades and deduplicate overlaps."""
    grouped: dict[tuple[str, dt.datetime, str, float, str], list[LegRecord]] = defaultdict(list)
    for leg in all_legs:
        key = (
            leg.source_file,
            leg.entry_dt,
            leg.direction,
            round(leg.entry_price, 4),
            leg.entry_signal,
        )
        grouped[key].append(leg)

    # Deduplicate overlapping setups across multiple split files by (entry_dt, dir, price, signal)
    dedup_seen: set[tuple[dt.datetime, str, float, str]] = set()
    dup_count = 0
    unique_groups: list[tuple[dt.datetime, list[LegRecord]]] = []

    for (_, ent_dt, direction, ent_p, sig), legs in sorted(
        grouped.items(), key=lambda kv: (kv[0][1], kv[0][0])
    ):
        sig_key = (ent_dt, direction, ent_p, sig)
        if sig_key in dedup_seen:
            dup_count += 1
            continue
        dedup_seen.add(sig_key)
        unique_groups.append((ent_dt, sorted(legs, key=lambda lg: (lg.exit_dt, lg.trade_num))))

    setups: list[SetupTrade] = []
    for idx, (ent_dt, legs) in enumerate(unique_groups, start=1):
        first = legs[0]
        last = legs[-1]
        _, rank, sess_det, smt, narr, ent_src, r1, r2, mss_tf, sweep_src, was_upg, liq_ctx = (
            parse_signal_comment(first.entry_signal)
        )
        sess_maj = infer_major_session(sess_det)

        total_qty = sum(lg.qty for lg in legs)
        net_pnl = sum(lg.net_pnl_usd for lg in legs)
        tp1_legs = [lg for lg in legs if lg.exit_signal == "TP1"]
        tp2_legs = [lg for lg in legs if lg.exit_signal == "TP2"]
        be_legs = [lg for lg in legs if lg.exit_signal == "BE"]
        sl_legs = [lg for lg in legs if lg.exit_signal == "SL"]

        tp1_pnl = sum(lg.net_pnl_usd for lg in tp1_legs)
        runner_pnl = net_pnl - tp1_pnl

        # Estimate exact peak setup MFE and worst setup MAE scaled to full position size
        peak_mfe_usd = max(
            (lg.mfe_usd * (total_qty / lg.qty) if lg.qty > 0 else lg.mfe_usd) for lg in legs
        )
        max_mae_usd = min(
            (lg.mae_usd * (total_qty / lg.qty) if lg.qty > 0 else lg.mae_usd) for lg in legs
        )

        # Normalize to 1R using configured risk_usd_default (exact under Normalized 1R mode)
        risk_usd = risk_usd_default if risk_usd_default > 0 else 100.0
        net_r = net_pnl / risk_usd
        peak_mfe_r = peak_mfe_usd / risk_usd
        max_mae_r = max_mae_usd / risk_usd

        if tp1_legs and tp2_legs:
            outcome = "TP1+TP2"
        elif tp1_legs and be_legs:
            outcome = "TP1+BE"
        elif tp1_legs and sl_legs:
            outcome = "TP1+SL"
        elif tp1_legs and len(legs) == 1:
            outcome = "TP1_FULL"
        elif tp2_legs and len(legs) == 1:
            outcome = "TP2_FULL"
        elif be_legs:
            outcome = "BE"
        elif sl_legs:
            outcome = "SL"
        else:
            outcome = "+".join(lg.exit_signal for lg in legs) or "OTHER"

        setups.append(
            SetupTrade(
                setup_id=idx,
                source_file=first.source_file,
                entry_dt=ent_dt,
                exit_dt=last.exit_dt,
                direction=first.direction,
                rank=rank,
                sess_detail=sess_det,
                sess_major=sess_maj,
                smt=smt,
                narrative=narr,
                entry_src=ent_src,
                plan_r1=r1,
                plan_r2=r2,
                entry_price=first.entry_price,
                total_qty=total_qty,
                risk_usd=risk_usd,
                net_pnl_usd=net_pnl,
                net_r=net_r,
                tp1_pnl_usd=tp1_pnl,
                runner_pnl_usd=runner_pnl,
                peak_mfe_r=peak_mfe_r,
                max_mae_r=max_mae_r,
                tp1_bars=tp1_legs[0].duration_bars if tp1_legs else None,
                final_bars=max(lg.duration_bars for lg in legs),
                outcome=outcome,
                legs=tuple(legs),
                mss_tf=mss_tf,
                sweep_src=sweep_src,
                was_upgraded=was_upg,
                liq_ctx=liq_ctx,
            )
        )

    return setups, dup_count


def compute_stats(r_series: list[float]) -> dict[str, float]:
    """Compute core expectancy, profit factor, drawdown, and streak stats from R list."""
    n = len(r_series)
    if n == 0:
        return {
            "n": 0,
            "wins": 0,
            "losses": 0,
            "wr": 0.0,
            "net_r": 0.0,
            "avg_r": 0.0,
            "pf": 0.0,
            "payoff": 0.0,
            "max_dd_r": 0.0,
            "ret_dd": 0.0,
            "max_loss_streak": 0,
        }
    wins = [r for r in r_series if r > 0]
    losses = [r for r in r_series if r < 0]
    gross_win = sum(wins)
    gross_loss = abs(sum(losses))
    net_r = sum(r_series)
    pf = gross_win / gross_loss if gross_loss > 0 else (99.9 if gross_win > 0 else 0.0)
    avg_win = mean(wins) if wins else 0.0
    avg_loss = abs(mean(losses)) if losses else 0.0
    payoff = avg_win / avg_loss if avg_loss > 0 else (99.9 if avg_win > 0 else 0.0)

    eq = 0.0
    peak = 0.0
    max_dd = 0.0
    cur_ls = 0
    max_ls = 0
    for r in r_series:
        eq += r
        if eq > peak:
            peak = eq
        max_dd = max(max_dd, peak - eq)
        if r < 0:
            cur_ls += 1
            max_ls = max(max_ls, cur_ls)
        else:
            cur_ls = 0

    return {
        "n": float(n),
        "wins": float(len(wins)),
        "losses": float(len(losses)),
        "wr": (len(wins) / n) * 100.0,
        "net_r": net_r,
        "avg_r": net_r / n,
        "pf": pf,
        "payoff": payoff,
        "max_dd_r": max_dd,
        "ret_dd": net_r / max_dd if max_dd > 0 else (99.9 if net_r > 0 else 0.0),
        "max_loss_streak": float(max_ls),
    }


def format_breakdown_table(
    title: str,
    groups: dict[str, list[SetupTrade]],
    preserve_order: bool = False,
) -> str:
    """Render a Markdown breakdown table (count-descending or insertion order)."""
    lines = [
        f"### {title}",
        "",
        "| Kategori | Setups | TP1+ Win% | TP2 Win% | Net R | Avg R | PF | Avg MFE (R) | Avg Dur (bar) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    ordered = (
        list(groups.items())
        if preserve_order
        else sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    )
    for label, items in ordered:
        st = compute_stats([t.net_r for t in items])
        tp1_wins = sum(1 for t in items if t.outcome in ("TP1+TP2", "TP1+BE", "TP1+SL", "TP1_FULL"))
        tp2_wins = sum(1 for t in items if t.outcome in ("TP1+TP2", "TP2_FULL"))
        wr1 = (tp1_wins / len(items)) * 100.0 if items else 0.0
        wr2 = (tp2_wins / len(items)) * 100.0 if items else 0.0
        avg_mfe = mean(t.peak_mfe_r for t in items) if items else 0.0
        avg_dur = mean(t.final_bars for t in items) if items else 0.0
        lines.append(
            f"| **{label}** | {len(items)} | {wr1:.1f}% ({tp1_wins}/{len(items)}) | "
            f"{wr2:.1f}% | {st['net_r']:+.2f}R | {st['avg_r']:+.2f}R | {st['pf']:.2f} | "
            f"{avg_mfe:.2f}R | {avg_dur:.1f} |"
        )
    lines.append("")
    return "\n".join(lines)


def simulate_tp2_cap(setups: list[SetupTrade], cap_r: float) -> dict[str, float]:
    """In-sample exploratory estimate of capping TP2 at `cap_r` on 50/50 TP1+BE setups."""
    sim_r: list[float] = []
    for t in setups:
        if t.outcome in ("TP1+TP2", "TP1+BE") and t.plan_r1 > 0:
            eff_r2 = max(min(t.plan_r2, cap_r), t.plan_r1)
            tp1_half = t.tp1_pnl_usd / t.risk_usd
            if t.peak_mfe_r >= eff_r2:
                sim_r.append(tp1_half + 0.5 * eff_r2)
            else:
                sim_r.append(tp1_half + (t.runner_pnl_usd / t.risk_usd))
        else:
            sim_r.append(t.net_r)
    return compute_stats(sim_r)


def render_report(
    input_files: list[Path],
    setups: list[SetupTrade],
    dup_count: int,
    props_list: list[tuple[str, dict[str, str]]],
) -> str:
    """Build a complete Markdown quantitative analysis report."""
    first_props = props_list[0][1] if props_list else {}
    symbol = first_props.get("Symbol", "UNKNOWN")
    tf = first_props.get("Timeframe", "UNKNOWN")
    gate_mode = first_props.get("Mode Gatekeeper", "?")
    bias_mode = first_props.get("Mode Alignment Bias HTF", "?")
    smt_mode = first_props.get("Mode Mesin SMT", "?")
    comp1 = first_props.get("Aset Pembanding 1 (Comp1)", "?")
    comp2 = first_props.get("Aset Pembanding 2 (Comp2 - Triad)", "?")
    comm = first_props.get("Commission", "0")
    slip = first_props.get("Slippage", "0 ticks")

    r_list = [t.net_r for t in setups]
    st = compute_stats(r_list)
    n = len(setups)
    tp1_wins = sum(1 for t in setups if t.outcome in ("TP1+TP2", "TP1+BE", "TP1+SL", "TP1_FULL"))
    tp2_wins = sum(1 for t in setups if t.outcome in ("TP1+TP2", "TP2_FULL"))
    be_cnt = sum(1 for t in setups if t.outcome in ("TP1+BE", "BE"))
    sl_cnt = sum(1 for t in setups if t.outcome == "SL")

    span_days = (setups[-1].exit_dt - setups[0].entry_dt).days + 1 if setups else 0
    gaps = [
        (setups[i].entry_dt - setups[i - 1].exit_dt).days
        for i in range(1, len(setups))
    ]
    max_gap_days = max(gaps) if gaps else 0

    tf_min = 5
    m_tf = re.search(r"(\d+)\s*minute", tf.lower())
    if m_tf:
        tf_min = int(m_tf.group(1))

    win_durs = [t.final_bars for t in setups if t.net_r > 0]
    loss_durs = [t.final_bars for t in setups if t.net_r < 0]

    lines: list[str] = [
        f"# Backtest Analysis Report — `{symbol}` ({tf})",
        "",
        f"- **Generated**: `{dt.datetime.now().strftime('%Y-%m-%d %H:%M')}`",
        f"- **Source Chunks**: {len(input_files)} file(s) (`{', '.join(p.name for p in input_files)}`; duplicates removed: `{dup_count}`)",
        f"- **Trading Span**: `{setups[0].entry_dt.strftime('%Y-%m-%d %H:%M')}` → `{setups[-1].exit_dt.strftime('%Y-%m-%d %H:%M')}` (~`{span_days}` calendar days)"
        if setups
        else "- **Trading Span**: N/A",
        f"- **Key Settings**: Gatekeeper=`{gate_mode}` | Bias=`{bias_mode}` | SMT=`{smt_mode}` (`{comp1}` / `{comp2}`) | Commission=`{comm}` | Slippage=`{slip}`",
        "",
    ]

    if n < 100:
        lines.extend(
            [
                f"> **Sample-Size Caution**: Total setup ter-fill saat ini **`N = {n}`** (target statistik minimal `100–200` setup across multi-regime). Semua temuan di bawah valid sebagai *in-sample observation* awal dan wajib diverifikasi ulang setelah potongan `.xlsx` 1 tahun penuh digabung.",
                "",
            ]
        )

    lines.extend(
        [
            "## 1. Headline Metrics (Per-Setup, 1R Normalized)",
            "",
            "| Metrik | Nilai | Catatan |",
            "| :--- | :---: | :--- |",
            f"| **Total Setups (Filled)** | **{n}** | {tp2_wins} TP2 / {be_cnt} TP1+BE / {sl_cnt} SL |",
            f"| **Win Rate (TP1+ / Full TP2)** | **{tp1_wins / n * 100:.1f}% / {tp2_wins / n * 100:.1f}%** | {tp1_wins}/{n} mencapai TP1+, {tp2_wins}/{n} penuh ke TP2 |"
            if n
            else "| **Win Rate** | 0% | - |",
            f"| **Net Return (R / USD)** | **{st['net_r']:+.2f}R** (`${sum(t.net_pnl_usd for t in setups):,.2f}`) | Basis 1R = `${setups[0].risk_usd:.0f}` |"
            if n
            else "| **Net Return** | 0R | - |",
            f"| **Expectancy / Setup** | **{st['avg_r']:+.2f}R** | Payoff Ratio `{st['payoff']:.2f}×` |",
            f"| **Profit Factor** | **{st['pf']:.2f}** | Gross Win / Gross Loss |",
            f"| **Max Drawdown (Closed R)** | **-{st['max_dd_r']:.2f}R** | Return/MaxDD `{st['ret_dd']:.2f}×`, Max Loss Streak `{int(st['max_loss_streak'])}` |",
            f"| **Trade Frequency & Max Dry Spell** | **{n / max(span_days / 7.0, 1.0):.2f} / minggu** | Jeda terpanjang tanpa trade: `{max_gap_days}` hari |",
            f"| **Avg / Median Holding Time** | **{mean(t.final_bars for t in setups):.1f}b ({mean(t.final_bars for t in setups) * tf_min / 60:.1f}j) / {median(t.final_bars for t in setups):.0f}b** | Timeframe `{tf}` |"
            if n
            else "| **Holding Time** | - | - |",
            f"| **Winner vs Loser Duration** | **{mean(win_durs):.1f}b vs {mean(loss_durs):.1f}b** | Winner rata-rata `{mean(win_durs) * tf_min / 60:.1f}j`, Loser `{mean(loss_durs) * tf_min / 60:.1f}j` |"
            if (win_durs and loss_durs)
            else "| **Winner vs Loser Duration** | - | - |",
        ]
    )

    comm_num = parse_float(comm.split()[0]) if comm and comm != "?" else 0.0
    slip_num = parse_float(slip.split()[0]) if slip and slip != "?" else 0.0
    has_baked_friction = comm_num > 0.0 or slip_num > 0.0

    if has_baked_friction:
        stress_header = "## 2. Friction Stress Test (Baked Broker Cost + Additional Stress)"
        stress_note = (
            f"> **Baked Cost Active**: Export TradingView ini sudah memotong `Commission = {comm}` "
            f"dan `Slippage = {slip}` langsung di dalam `Net R`. Baris di bawah menambahkan stress ekstra "
            "di atas biaya riil tersebut (tanpa *double-counting*)."
        )
        stress_rows = (
            ("Exported Real Cost (1.0× baked)", 0.00),
            ("Extra Stress (+0.05R / ~2.0×)", 0.05),
            ("Heavy Extra (+0.10R / ~3.0×)", 0.10),
            ("Extreme Extra (+0.15R / ~4.0×)", 0.15),
        )
    else:
        stress_header = "## 2. Friction Stress Test (Realistic Spread + Commission + Slippage)"
        stress_note = ""
        stress_rows = (
            ("Raw Export (0×)", 0.00),
            ("Realistic 1.0× (Gold CFD ~0.10R)", 0.10),
            ("Stress 1.5× (~0.15R)", 0.15),
            ("Heavy Stress 2.0× (~0.20R)", 0.20),
        )

    lines.extend(["", stress_header, ""])
    if stress_note:
        lines.extend([stress_note, ""])
    lines.extend(
        [
            "| Skenario Biaya | Tambahan Cost / Setup | Net R | Avg R | Profit Factor | Max DD (R) |",
            "| :--- | :---: | :---: | :---: | :---: | :---: |",
        ]
    )

    for label, cost_r in stress_rows:
        adj = [r - cost_r for r in r_list]
        ast = compute_stats(adj)
        lines.append(
            f"| **{label}** | `-{cost_r:.2f}R` | {ast['net_r']:+.2f}R | {ast['avg_r']:+.2f}R | "
            f"{ast['pf']:.2f} | -{ast['max_dd_r']:.2f}R |"
        )

    lines.extend(["", "## 3. Trade-by-Trade Audit (Awal sampai Akhir)", ""])
    lines.append(
        "| # | Entry (Chart TZ) | Dir | Rank | Sesi | SMT | Narr | Entry | Plan R1/R2 | Outcome | Net R | MFE (R) | MAE (R) | Dur (TP1 / End) |"
    )
    lines.append(
        "| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |"
    )
    for t in setups:
        tp1_b = f"{t.tp1_bars}b" if t.tp1_bars is not None else "-"
        lines.append(
            f"| {t.setup_id} | `{t.entry_dt.strftime('%Y-%m-%d %H:%M')}` | {t.direction} | **{t.rank}** | "
            f"`{t.sess_detail}` | `{t.smt}` | `{t.narrative}` | `{t.entry_src}` | "
            f"`{t.plan_r1:.1f}/{t.plan_r2:.1f}` | **{t.outcome}** | **{t.net_r:+.2f}R** | "
            f"`+{t.peak_mfe_r:.2f}R` | `{t.max_mae_r:.2f}R` | `{tp1_b} / {t.final_bars}b` |"
        )
    lines.append("")

    # Breakdowns
    lines.append("## 4. Performance Breakdowns")
    lines.append("")
    by_sess_maj: dict[str, list[SetupTrade]] = defaultdict(list)
    by_sess_det: dict[str, list[SetupTrade]] = defaultdict(list)
    by_smt: dict[str, list[SetupTrade]] = defaultdict(list)
    by_rank: dict[str, list[SetupTrade]] = defaultdict(list)
    by_ent: dict[str, list[SetupTrade]] = defaultdict(list)
    by_narr: dict[str, list[SetupTrade]] = defaultdict(list)
    by_dir: dict[str, list[SetupTrade]] = defaultdict(list)
    by_r1_bucket: dict[str, list[SetupTrade]] = defaultdict(list)
    by_r2_bucket: dict[str, list[SetupTrade]] = defaultdict(list)
    by_month: dict[str, list[SetupTrade]] = defaultdict(list)
    by_core_sess: dict[str, list[SetupTrade]] = defaultdict(list)

    for t in setups:
        by_sess_maj[t.sess_major].append(t)
        by_sess_det[t.sess_detail].append(t)
        by_smt[t.smt].append(t)
        by_rank[f"Rank {t.rank}"].append(t)
        by_ent[t.entry_src].append(t)
        by_narr[t.narrative].append(t)
        by_dir[t.direction].append(t)
        by_r1_bucket["Plan R1 <= 3.0R" if t.plan_r1 <= 3.0 else "Plan R1 > 3.0R"].append(t)
        by_r2_bucket["Plan R2 <= 4.0R" if t.plan_r2 <= 4.0 else "Plan R2 > 4.0R"].append(t)
        by_month[t.entry_dt.strftime("%Y-%m")].append(t)
        core_lbl = (
            "Core (LDN + LDN/SB + NY-AM)"
            if t.sess_detail in ("LDN", "LDN/SB", "NY-AM")
            else "Non-Core (ASIA + LDNC + NY-PM/SB)"
        )
        by_core_sess[core_lbl].append(t)

    lines.append(
        format_breakdown_table(
            "By Month (Chronological Equity Regime)",
            dict(sorted(by_month.items())),
            preserve_order=True,
        )
    )
    lines.append(format_breakdown_table("By Core vs Non-Core Sessions", by_core_sess))
    lines.append(format_breakdown_table("By 3 Major Sessions (ASIA / LDN / NY)", by_sess_maj))
    lines.append(format_breakdown_table("By Sub-Session", by_sess_det))
    lines.append(format_breakdown_table("By SMT Confluence", by_smt))
    lines.append(format_breakdown_table("By Rank", by_rank))
    lines.append(format_breakdown_table("By Entry PD Array Source", by_ent))
    lines.append(format_breakdown_table("By Narrative", by_narr))
    lines.append(format_breakdown_table("By Direction (BUY vs SELL)", by_dir))
    lines.append(format_breakdown_table("By Planned TP1 Target Distance", by_r1_bucket))
    lines.append(format_breakdown_table("By Planned TP2 Target Distance", by_r2_bucket))

    if any(t.mss_tf for t in setups):
        by_mss_tf: dict[str, list[SetupTrade]] = defaultdict(list)
        by_swp_src_tf: dict[str, list[SetupTrade]] = defaultdict(list)
        by_mtf_align: dict[str, list[SetupTrade]] = defaultdict(list)
        for t in setups:
            mss_lbl = t.mss_tf or "UNKNOWN"
            sw_tf = t.sweep_src.split("/")[0].strip() if t.sweep_src else "UNKNOWN"
            by_mss_tf[mss_lbl].append(t)
            by_swp_src_tf[sw_tf].append(t)
            if sw_tf == mss_lbl:
                align_lbl = "Same-TF"
            elif sw_tf in ("M1", "M3", "M5", "M15"):
                align_lbl = "Cross-TF LTF Fallback"
            else:
                align_lbl = f"HTF / External ({sw_tf})"
            by_mtf_align[align_lbl].append(t)
        lines.append(format_breakdown_table("By MSS Timeframe", by_mss_tf))
        lines.append(format_breakdown_table("By Sweep Source TF", by_swp_src_tf))
        lines.append(format_breakdown_table("Same-TF vs Cross-TF Fallback", by_mtf_align))

    if any(t.liq_ctx for t in setups):
        by_liq_ctx: dict[str, list[SetupTrade]] = defaultdict(list)
        for t in setups:
            by_liq_ctx[t.liq_ctx or "UNKNOWN"].append(t)
        lines.append(format_breakdown_table("By LRLR / HRLR Liquidity Context", by_liq_ctx))

    # Exploratory TP2 Cap sensitivity
    lines.extend(
        [
            "## 5. In-Sample Exploratory Sensitivity: TP2 R-Cap (Runner Conversion)",
            "",
            "| Cap Maksimal TP2 | Net R | Avg R | Profit Factor | Delta vs Baseline |",
            "| :--- | :---: | :---: | :---: | :---: |",
            f"| **Baseline (Tanpa Cap R2)** | {st['net_r']:+.2f}R | {st['avg_r']:+.2f}R | {st['pf']:.2f} | `0.00R` |",
        ]
    )
    for cap in (3.5, 4.0, 4.5, 5.0):
        cst = simulate_tp2_cap(setups, cap)
        delta = cst["net_r"] - st["net_r"]
        lines.append(
            f"| **Cap TP2 <= {cap:.1f}R** | {cst['net_r']:+.2f}R | {cst['avg_r']:+.2f}R | "
            f"{cst['pf']:.2f} | `{delta:+.2f}R` |"
        )
    lines.append("")

    # Data integrity checks
    integrity_notes: list[str] = []
    if symbol.startswith("FX:") and comp1.startswith("OANDA:"):
        integrity_notes.append(
            f"- **Cross-Broker SMT Feed Mismatch**: Chart memakai **`{symbol}`** sedangkan Comp1 memakai **`{comp1}`**. Samakan broker chart dengan pembanding (mis. `OANDA:XAUUSD` + `OANDA:XAGUSD`) agar timestamp/tick parity 100% akurat."
        )
    if len(input_files) > 1:
        chunk_smt = defaultdict(int)
        chunk_tot = defaultdict(int)
        for t in setups:
            chunk_tot[t.source_file] += 1
            if t.smt != "NONE":
                chunk_smt[t.source_file] += 1
        zero_smt_chunks = [fn for fn, tot in chunk_tot.items() if tot > 0 and chunk_smt[fn] == 0]
        if zero_smt_chunks and any(v > 0 for v in chunk_smt.values()):
            integrity_notes.append(
                f"- **Secondary Symbol 10K History Cutoff (SMT Blindness di Chunk Lama)**: `{len(zero_smt_chunks)}` chunk lama (`{', '.join(sorted(zero_smt_chunks))}`) memiliki **0% SMT** (`100% NONE`) karena TradingView Essential hanya memuat `10.000` bar terbaru untuk simbol `request.security()` pembanding. Akibatnya, metrik chunk lama mencerminkan performa *tanpa* SMT."
            )
    micro_sl = [
        t for t in setups if t.total_qty > 0 and (t.risk_usd / t.total_qty) < 3.0
    ]
    if micro_sl:
        micro_wins = sum(1 for t in micro_sl if t.net_r > 0)
        integrity_notes.append(
            f"- **Micro-SL Hazard (`SL < $3.00`)**: Ditemukan `{len(micro_sl)}` setup dengan jarak SL sangat sempit (`< $3.00`, terkecil `${min(t.risk_usd / t.total_qty for t in micro_sl):.2f}`) dengan Win Rate `{micro_wins}/{len(micro_sl)}` (`{micro_wins / len(micro_sl) * 100:.0f}%`). Perlu floor `min_sl_atr` agar limit `FVG50` tidak memasang SL seukuran spread."
        )
    if integrity_notes:
        lines.extend(["## 6. Data Integrity & Structural Alerts", ""] + integrity_notes + [""])

    return "\n".join(lines).rstrip() + "\n"


def discover_xlsx(inputs: list[Path]) -> list[Path]:
    """Collect and sort `.xlsx` files from explicit paths or directories."""
    found: list[Path] = []
    for p in inputs:
        if p.is_dir():
            found.extend(sorted(p.glob("*.xlsx")))
        elif p.is_file() and p.suffix.lower() == ".xlsx":
            found.append(p)
        else:
            raise FileNotFoundError(f"Input path not found or unsupported: {p}")
    return sorted(set(found))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Merge and analyze one or more TradingView Strategy Tester .xlsx exports."
    )
    parser.add_argument(
        "--input",
        nargs="+",
        type=Path,
        required=True,
        help="Directory or .xlsx file(s) exported from TradingView Strategy Tester.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional Markdown output path (e.g., backtest/reports/xauusd_m5_report.md).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args(argv)
    files = discover_xlsx(args.input)
    if not files:
        LOGGER.error("No .xlsx files found in %s", args.input)
        return 1

    all_legs: list[LegRecord] = []
    props_list: list[tuple[str, dict[str, str]]] = []
    risk_usd = 100.0
    for fpath in files:
        legs, props = extract_legs(fpath)
        LOGGER.info("Loaded %s: %d leg(s)", fpath.name, len(legs))
        all_legs.extend(legs)
        props_list.append((fpath.name, props))
        if "Nilai 1R Backtest ($ per Trade)" in props:
            risk_usd = parse_float(props["Nilai 1R Backtest ($ per Trade)"], 100.0)

    setups, dup_count = build_setups(all_legs, risk_usd_default=risk_usd)
    report = render_report(files, setups, dup_count, props_list)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
        LOGGER.info("Wrote report to %s (%d unique setup(s))", args.out, len(setups))
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
