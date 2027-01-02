#!/usr/bin/env python3
"""Build TradingView-ready Pine Script v6 pair bundles from core templates and YAML presets."""

from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path
import re
from typing import Any

import yaml

LOGGER = logging.getLogger("build_pairs")

PRESET_TAG_RE = re.compile(r"\s*//\s*@preset:([A-Za-z0-9_]+)\s*$")
INPUT_CALL_RE = re.compile(r"\b(input\.[A-Za-z0-9_]+)\s*\(")
INDICATOR_DECL_RE = re.compile(r"^(\s*)(?:indicator|strategy)\s*\(.*\)\s*$")

DEFAULT_PAIRS: tuple[str, ...] = ("xauusd", "nasdaq")

COMPONENT_SPECS: tuple[tuple[str, Path, str, str], ...] = (
    ("compass", Path("core/compass_map.pine"), "01_compass_{pair}.pine", "1.Compass"),
    ("compass_v4", Path("core/compass_map_v4.pine"), "01_compass_{pair}_v4.pine", "1B.Compass-v4"),
    ("trigger_single", Path("core/trigger_position.pine"), "indicators/01_trigger_single_{pair}.pine", "2A.Trigger-Single"),
    ("trigger_single_v66", Path("core/trigger_position_v66.pine"), "indicators/01_trigger_single_{pair}_v66.pine", "2A.Trigger-Single-v6.6"),
    ("trigger_mtf", Path("core/mtf_trigger.pine"), "indicators/02_trigger_mtf_{pair}.pine", "2B.Trigger-MTF"),
    ("trigger_mtf_v11", Path("core/mtf_trigger_v11.pine"), "indicators/02_trigger_mtf_{pair}_v11.pine", "2B.Trigger-MTF-v1.1"),
    ("ict_map_mtf_v10", Path("core/ict_map_mtf_v10.pine"), "maps/01_ict_map_mtf_{pair}_v10.pine", "2C.ICT-Map-MTF-v1.0"),
    ("ob_vp_map_v10", Path("core/ob_vp_map_v10.pine"), "maps/02_ob_vp_map_{pair}_v10.pine", "2D.OB-VP-Map-v1.0"),
    ("backtest_single", Path("core/backtest_lite.pine"), "strategies/01_backtest_single_{pair}.pine", "3A.Backtest-Single"),
    ("backtest_mtf", Path("core/mtf_backtest.pine"), "strategies/02_backtest_mtf_{pair}.pine", "3B.Backtest-MTF"),
)

COMPASS_V4_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.Comp4", "[XAU] Funded Compass v4: Daily Filter + KZ + ERL & PO3"),
    "nasdaq": ("NQ.Comp4", "[NQ] Funded Compass v4: Daily Filter + KZ + ERL & PO3"),
}

SINGLE_TRIGGER_V66_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.Tr66", "[XAU] Funded Trigger v6.6: ICT Gold + Triad/Pair SMT"),
    "nasdaq": ("NQ.Tr66", "[NQ] Funded Trigger v6.6: ICT Index + GxT Triad SMT"),
}

MTF_TRIGGER_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.MTF.I", "[XAU] Funded MTF Trigger v1.0: ICT M15>M5>M3 + SMT + QBox"),
    "nasdaq": ("NQ.MTF.I", "[NQ] Funded MTF Trigger v1.0: ICT M15>M5>M3 + GxT SMT + QBox"),
}

MTF_TRIGGER_V11_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.M11", "[XAU] Funded MTF Trigger v1.1: ICT M15>M5>M3 + GxT SMT + QBox"),
    "nasdaq": ("NQ.M11", "[NQ] Funded MTF Trigger v1.1: ICT M15>M5>M3 + GxT SMT + QBox"),
}

ICT_MAP_MTF_V10_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.Map10", "[XAU] ICT Map Annotator v1.0: MTF + H1/H4 CE + SMT + QBox"),
    "nasdaq": ("NQ.Map10", "[NQ] ICT Map Annotator v1.0: MTF + H1/H4 CE + SMT + QBox"),
}

OB_VP_MAP_V10_PAIR_META: dict[str, tuple[str, str]] = {
    "xauusd": ("XAU.OBVP", "[XAU] ICT OB & Volume Profile Map v1.0"),
    "nasdaq": ("NQ.OBVP", "[NQ] ICT OB & Volume Profile Map v1.0"),
}

OB_VP_MAP_TRIGGER_KEYS: tuple[str, ...] = (
    "use_smooth_atr",
    "disp_atr_mult",
    "min_fvg_atr",
    "sess_asia",
    "sess_ldn",
    "sess_ny",
    "sess_nypm",
)

GATEKEEPER_ONLY_KEYS: tuple[str, ...] = (
    "gate_mode",
    "adr_mode",
    "adr_avoid_pct",
    "sd_pd_mode",
    "sd_asia_mode",
    "sd_asia_min_adr",
    "avoid_fri_pm",
    "fri_pm_hour",
)

ENTRY_EXEC_ONLY_KEYS: tuple[str, ...] = (
    "fvg_entry_lvl",
    "sl_buf_mode",
    "sl_buf_val",
    "min_sl_atr",
    "min_sl_action",
    "min_sl_pct",
    "max_sl_atr",
    "be_offset_atr",
    "protect_active",
    "sess_exp_limit",
    "dol_obs_mode",
    "max_tp1_rr",
    "max_tp2_rr",
    "cap_tp_adr",
    "extend_bars",
    "conf_ent_buf_mode",
    "conf_ent_buf_val",
)

BACKTEST_PAIR_META: dict[str, tuple[str, str, float, int]] = {
    "xauusd": ("XAU.BT", "[XAU] Funded Backtest Strat v3.3: ICT Gold + 3-Sess + SMT", 0.003, 20),
    "nasdaq": ("NQ.BT", "[NQ] Funded Backtest Strat v3.3: ICT Index + 3-Sess + GxT SMT", 0.002, 10),
}

MTF_BACKTEST_PAIR_META: dict[str, tuple[str, str, float, int]] = {
    "xauusd": ("XAU.MTF", "[XAU] MTF Backtest v1.1: ICT M15>M5>M3 + SMT + QBox", 0.003, 20),
    "nasdaq": ("NQ.MTF", "[NQ] MTF Backtest v1.1: ICT M15>M5>M3 + GxT SMT + QBox", 0.002, 10),
}


def build_compass_v4_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `compass_map_v4` preset values from `preset['compass']` without modifying YAML."""
    comp_preset = dict(preset["compass"])
    if pair in COMPASS_V4_PAIR_META:
        short_title, full_title = COMPASS_V4_PAIR_META[pair]
    else:
        tag = str(preset.get("pair", pair)).upper()
        short_title = f"{tag[:4]}.Comp4"
        full_title = f"[{tag}] Funded Compass v4: Daily Filter + KZ + ERL & PO3"
    comp_preset["indicator_decl"] = (
        f'indicator("{full_title}", shorttitle="{short_title}", overlay=true, '
        "max_lines_count=400, max_labels_count=400, max_boxes_count=400, max_bars_back=5000)"
    )
    return comp_preset


def build_single_trigger_preset(preset: dict[str, Any]) -> dict[str, Any]:
    """Derive `trigger_position` indicator() preset values without Gatekeeper keys."""
    st_preset = dict(preset["trigger"])
    for gk_key in GATEKEEPER_ONLY_KEYS:
        st_preset.pop(gk_key, None)
    return st_preset


def _build_indicator_preset_with_meta(
    preset: dict[str, Any],
    pair: str,
    meta_map: dict[str, tuple[str, str]],
    fallback_short_fmt: str,
    fallback_title_fmt: str,
) -> dict[str, Any]:
    """Derive indicator() preset values without Gatekeeper keys and with versioned header."""
    ind_preset = dict(preset["trigger"])
    for gk_key in GATEKEEPER_ONLY_KEYS:
        ind_preset.pop(gk_key, None)
    if pair in meta_map:
        short_title, full_title = meta_map[pair]
    else:
        tag = str(preset.get("pair", pair)).upper()
        short_title = fallback_short_fmt.format(tag=tag[:5])
        full_title = fallback_title_fmt.format(tag=tag)
    ind_preset["indicator_decl"] = (
        f'indicator("{full_title}", shorttitle="{short_title}", overlay=false, '
        "max_lines_count=500, max_labels_count=500, max_boxes_count=500, calc_bars_count=0)"
    )
    return ind_preset


def build_mtf_trigger_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `mtf_trigger` indicator() preset values without Gatekeeper keys."""
    return _build_indicator_preset_with_meta(
        preset,
        pair,
        MTF_TRIGGER_PAIR_META,
        "{tag}.MTF.I",
        "[{tag}] Funded MTF Trigger v1.0: ICT M15>M5>M3 + GxT SMT + QBox",
    )


def build_single_trigger_v66_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `trigger_position_v66` indicator() preset values without Gatekeeper keys."""
    return _build_indicator_preset_with_meta(
        preset,
        pair,
        SINGLE_TRIGGER_V66_PAIR_META,
        "{tag}.Tr66",
        "[{tag}] Funded Trigger v6.6: ICT + GxT Triad SMT",
    )


def build_mtf_trigger_v11_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `mtf_trigger_v11` indicator() preset values without Gatekeeper keys."""
    return _build_indicator_preset_with_meta(
        preset,
        pair,
        MTF_TRIGGER_V11_PAIR_META,
        "{tag}.M11",
        "[{tag}] Funded MTF Trigger v1.1: ICT M15>M5>M3 + GxT SMT + QBox",
    )


def build_ict_map_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `ict_map_mtf_v10` pure map preset values without Gatekeeper or entry/SL/TP keys."""
    map_preset = _build_indicator_preset_with_meta(
        preset,
        pair,
        ICT_MAP_MTF_V10_PAIR_META,
        "{tag}.Map10",
        "[{tag}] ICT Map Annotator v1.0: MTF + H1/H4 CE + SMT + QBox",
    )
    for exec_key in ENTRY_EXEC_ONLY_KEYS:
        map_preset.pop(exec_key, None)
    return map_preset


def build_ob_vp_map_preset(preset: dict[str, Any], pair: str) -> dict[str, Any]:
    """Derive `ob_vp_map_v10` pure OB + VP map preset values (8 keys from `preset['trigger']`)."""
    trig = preset["trigger"]
    ob_preset: dict[str, Any] = {key: trig[key] for key in OB_VP_MAP_TRIGGER_KEYS}
    if pair in OB_VP_MAP_V10_PAIR_META:
        short_title, full_title = OB_VP_MAP_V10_PAIR_META[pair]
    else:
        tag = str(preset.get("pair", pair)).upper()
        short_title = f"{tag[:4]}.OBVP"
        full_title = f"[{tag}] ICT OB & Volume Profile Map v1.0"
    ob_preset["indicator_decl"] = (
        f'indicator("{full_title}", shorttitle="{short_title}", overlay=true, '
        "max_lines_count=500, max_labels_count=500, max_boxes_count=500, "
        "max_bars_back=5000, calc_bars_count=0)"
    )
    return ob_preset


def build_backtest_preset(
    preset: dict[str, Any], pair: str, component_key: str = "backtest_single"
) -> dict[str, Any]:
    """Derive `backtest_lite` / `mtf_backtest` strategy() preset values from `preset['trigger']`."""
    bt_preset = dict(preset["trigger"])
    bt_preset.pop("extend_bars", None)
    is_mtf = component_key == "backtest_mtf"
    meta_map = MTF_BACKTEST_PAIR_META if is_mtf else BACKTEST_PAIR_META
    if pair in meta_map:
        short_title, full_title, comm_val, slip_ticks = meta_map[pair]
    else:
        tag = str(preset.get("pair", pair)).upper()
        short_title = f"{tag[:6]}.MTF" if is_mtf else f"{tag[:7]}.BT"
        full_title = (
            f"[{tag}] MTF Backtest v1.1: ICT M15>M5>M3 + GxT SMT + QBox"
            if is_mtf
            else f"[{tag}] Funded Backtest Strat v3.3: ICT + 3-Sess + GxT SMT"
        )
        comm_val = 0.003
        slip_ticks = 20
    bt_preset["indicator_decl"] = (
        f'strategy("{full_title}", shorttitle="{short_title}", overlay=true, '
        "initial_capital=100000, default_qty_type=strategy.fixed, default_qty_value=2, "
        f"commission_type=strategy.commission.percent, commission_value={comm_val}, "
        f"slippage={slip_ticks}, "
        "pyramiding=0, margin_long=1, margin_short=1, calc_on_every_tick=false, "
        "process_orders_on_close=false, max_lines_count=500, max_labels_count=500, "
        "max_boxes_count=500, calc_bars_count=0)"
    )
    return bt_preset


def format_pine_literal(value: Any) -> str:
    """Format a Python scalar into a Pine Script v6 literal.

    Args:
        value: Scalar value loaded from YAML (`bool`, `int`, `float`, or `str`).

    Returns:
        Pine Script literal string (`true`/`false`, numeric literal, or double-quoted string).

    Raises:
        TypeError: If `value` is not a supported scalar type.
    """
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return f"{value}"
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    raise TypeError(f"Unsupported preset value type {type(value).__name__}: {value!r}")


def find_first_arg_span(line: str) -> tuple[int, int]:
    """Locate the character span `[start, end)` of the first argument in `input.*(...)`.

    Handles nested parentheses/brackets and single/double-quoted string literals.

    Args:
        line: Source line containing an `input.<type>(...)` call (without `@preset:` tag).

    Returns:
        Tuple of `(start_idx, end_idx)` covering the first argument expression.

    Raises:
        ValueError: If no `input.*(` call or valid first argument boundary is found.
    """
    match = INPUT_CALL_RE.search(line)
    if match is None:
        raise ValueError(f"Expected input.*(...) call in line: {line!r}")

    open_paren_idx = match.end() - 1
    idx = open_paren_idx + 1
    length = len(line)
    while idx < length and line[idx].isspace():
        idx += 1
    arg_start = idx

    depth = 0
    in_quote: str | None = None
    escaped = False

    while idx < length:
        ch = line[idx]
        if in_quote is not None:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_quote:
                in_quote = None
        else:
            if ch in ('"', "'"):
                in_quote = ch
            elif ch in ("(", "["):
                depth += 1
            elif ch in (")", "]"):
                if depth == 0:
                    return arg_start, idx
                depth -= 1
            elif ch == "," and depth == 0:
                return arg_start, idx
        idx += 1

    raise ValueError(f"Unterminated input.*(...) call in line: {line!r}")


def render_preset_line(line: str, key: str, value: Any) -> str:
    """Apply a preset value to a single `@preset:<key>` line and strip the marker.

    Args:
        line: Raw line from the core Pine Script file.
        key: Preset key extracted from `// @preset:<key>`.
        value: Target preset value from `preset.yaml`.

    Returns:
        Transformed Pine Script line without the `// @preset:<key>` comment.

    Raises:
        ValueError: If the line structure does not match `indicator(...)` or `input.*(...)`.
    """
    clean_line = PRESET_TAG_RE.sub("", line).rstrip()

    if key == "indicator_decl":
        stripped_val = value.strip() if isinstance(value, str) else ""
        if not (stripped_val.startswith("indicator(") or stripped_val.startswith("strategy(")):
            raise ValueError(
                "Preset 'indicator_decl' must be an indicator(...) or strategy(...) string, "
                f"got: {value!r}"
            )
        decl_match = INDICATOR_DECL_RE.match(clean_line)
        if decl_match is None:
            raise ValueError(
                f"Expected indicator(...) or strategy(...) declaration in line: {clean_line!r}"
            )
        indent = decl_match.group(1)
        return f"{indent}{stripped_val}"

    arg_start, arg_end = find_first_arg_span(clean_line)
    literal = format_pine_literal(value)
    return f"{clean_line[:arg_start]}{literal}{clean_line[arg_end:]}"


def build_component(
    core_path: Path,
    preset_section: dict[str, Any],
    pair: str,
    component_label: str,
    core_rel_path: str,
) -> str:
    """Compile one Pine Script bundle from a core template and preset dictionary.

    Args:
        core_path: Path to the canonical core `.pine` file.
        preset_section: Dictionary mapping `@preset:` keys to preset values.
        pair: Pair slug (e.g., `"xauusd"`, `"nasdaq"`).
        component_label: Human-readable component label (e.g., `"1.Compass"`).
        core_rel_path: Relative path string shown in the generated file header.

    Returns:
        Complete generated Pine Script source text ending with a newline.

    Raises:
        ValueError: On missing `//@version=6`, duplicate tags, or key mismatches.
    """
    raw_lines = core_path.read_text(encoding="utf-8").splitlines()
    if not raw_lines or raw_lines[0].strip() != "//@version=6":
        raise ValueError(f"{core_path} line 1 must be '//@version=6'")

    seen_keys: set[str] = set()
    output_lines: list[str] = [
        raw_lines[0],
        f"// AUTO-GENERATED PAIR BUNDLE: {pair.upper()} ({component_label})",
        f"// Source: {core_rel_path} + pairs/{pair}/preset.yaml — DO NOT EDIT MANUALLY",
        f"// Rebuild: python3 scripts/build_pairs.py --pairs {pair}",
    ]

    for line_no, line in enumerate(raw_lines[1:], start=2):
        tag_match = PRESET_TAG_RE.search(line)
        if tag_match is None:
            output_lines.append(line)
            continue

        key = tag_match.group(1)
        if key in seen_keys:
            raise ValueError(f"Duplicate @preset:{key} in {core_path}:{line_no}")
        if key not in preset_section:
            raise ValueError(
                f"Missing key {key!r} in pairs/{pair}/preset.yaml for {core_path}:{line_no}"
            )
        seen_keys.add(key)
        output_lines.append(render_preset_line(line, key, preset_section[key]))

    extra_keys = sorted(set(preset_section.keys()) - seen_keys)
    if extra_keys:
        raise ValueError(
            f"Unused keys in pairs/{pair}/preset.yaml for {core_path.name}: {extra_keys}"
        )

    return "\n".join(output_lines) + "\n"


def load_preset(preset_path: Path) -> dict[str, Any]:
    """Load and validate the top-level structure of a pair `preset.yaml`.

    Args:
        preset_path: Path to `pairs/<pair>/preset.yaml`.

    Returns:
        Parsed YAML mapping.

    Raises:
        ValueError: If YAML is malformed or missing `compass`/`trigger` mappings.
    """
    data = yaml.safe_load(preset_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Preset file must contain a YAML mapping: {preset_path}")
    for section in ("compass", "trigger"):
        if not isinstance(data.get(section), dict):
            raise ValueError(f"Missing '{section}' mapping in {preset_path}")
    return data


def build_pair(repo_root: Path, pair: str, components: set[str] | None = None) -> list[Path]:
    """Generate Compass, Trigger, and Backtest Pine Script bundles for a single pair.

    Args:
        repo_root: Repository root directory.
        pair: Pair directory name under `pairs/` (e.g., `"xauusd"`).
        components: Optional subset of component keys to build (`compass`, `trigger`, `backtest`).

    Returns:
        List of generated output file paths.
    """
    pair_dir = repo_root / "pairs" / pair
    preset_path = pair_dir / "preset.yaml"
    if not preset_path.is_file():
        raise FileNotFoundError(f"Preset file not found: {preset_path}")

    preset = load_preset(preset_path)
    written: list[Path] = []

    for section_key, core_rel, out_pattern, comp_label in COMPONENT_SPECS:
        if components is not None and section_key not in components:
            continue
        core_path = repo_root / core_rel
        if section_key in ("backtest_single", "backtest_mtf"):
            preset_section = build_backtest_preset(preset, pair, component_key=section_key)
        elif section_key == "trigger_mtf":
            preset_section = build_mtf_trigger_preset(preset, pair)
        elif section_key == "trigger_mtf_v11":
            preset_section = build_mtf_trigger_v11_preset(preset, pair)
        elif section_key == "ict_map_mtf_v10":
            preset_section = build_ict_map_preset(preset, pair)
        elif section_key == "ob_vp_map_v10":
            preset_section = build_ob_vp_map_preset(preset, pair)
        elif section_key == "compass_v4":
            preset_section = build_compass_v4_preset(preset, pair)
        elif section_key == "trigger_single":
            preset_section = build_single_trigger_preset(preset)
        elif section_key == "trigger_single_v66":
            preset_section = build_single_trigger_v66_preset(preset, pair)
        else:
            preset_section = preset[section_key]
        compiled = build_component(
            core_path=core_path,
            preset_section=preset_section,
            pair=pair,
            component_label=comp_label,
            core_rel_path=core_rel.as_posix(),
        )
        out_path = pair_dir / out_pattern.format(pair=pair)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(compiled, encoding="utf-8")
        written.append(out_path)
        LOGGER.info(
            "Built %s (%d preset keys)",
            out_path.relative_to(repo_root),
            len(preset_section),
        )

    return written


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Build TradingView Pine Script v6 pair bundles from core/ + preset.yaml."
    )
    parser.add_argument(
        "--pairs",
        nargs="+",
        default=list(DEFAULT_PAIRS),
        help="Pair folders under pairs/ to build (default: xauusd nasdaq).",
    )
    parser.add_argument(
        "--components",
        nargs="+",
        choices=[spec[0] for spec in COMPONENT_SPECS],
        default=None,
        help="Optional subset of components to build (default: all).",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for building pair bundles."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args(argv)
    repo_root: Path = args.root.resolve()
    components = set(args.components) if args.components is not None else None

    for pair in args.pairs:
        build_pair(repo_root, pair, components=components)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
