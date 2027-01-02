#!/usr/bin/env python3
"""Static linter for Pine Script v6 core, pair bundles, and strategy mirror."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import logging
from pathlib import Path
import re
from typing import Any

import yaml

LOGGER = logging.getLogger("lint_pine")

MAX_SECURITY_CALLS = 40
ALLOWED_TA_FUNCS: frozenset[str] = frozenset(
    {
        "f_htf_bias",
        "f_htf_irl_fvg",
        "f_htf_irl_step",
        "f_htf_irl_of_step",
        "f_htf_ob_step",
        "f_htf_bias_and_irl",
        "f_htf_bias_irl_gap",
        "f_daily_bundle",
        "f_htf_daily_bundle",
        "f_track_sess",
        "f_track_sess_erl",
    }
)
SHARED_GATE_KEYS: tuple[str, ...] = (
    "adr_mode",
    "adr_avoid_pct",
    "sd_pd_mode",
    "sd_asia_mode",
    "sd_asia_min_adr",
    "avoid_fri_pm",
    "fri_pm_hour",
)
SHARED_SESSION_KEYS: tuple[str, ...] = (
    "en_asia_kz",
    "sess_asia",
    "en_ldn_kz",
    "sess_ldn",
    "en_ny_kz",
    "sess_ny",
    "en_ldnc_kz",
    "sess_ldnc",
    "en_nypm_kz",
    "sess_nypm",
    "sb_scope",
    "en_macros",
)
INDICATOR_EXCLUDED_GATE_KEYS: tuple[str, ...] = ("gate_mode",) + SHARED_GATE_KEYS
MAP_EXCLUDED_EXEC_KEYS: tuple[str, ...] = (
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
MAP_FORBIDDEN_TOKENS: tuple[str, ...] = ("ActivePlan", "TradeProposal", "TradeVis", "◄ ENTRY")
OB_VP_MAP_PRESET_KEYS: tuple[str, ...] = (
    "use_smooth_atr",
    "disp_atr_mult",
    "min_fvg_atr",
    "sess_asia",
    "sess_ldn",
    "sess_ny",
    "sess_nypm",
)

DEPRECATED_V5_RE = re.compile(r"(?<![.\w])(study|security|iff|tostring)\s*\(")
INVALID_BUILTIN_RE = re.compile(r"(?<![.\w])(dayofyear)\s*\(")
NZ_BOOL_RE = re.compile(r"\bnz\s*\([^)]*,\s*(?:true|false)\s*\)")
NZ_STRING_RE = re.compile(r'\bnz\s*\([^)]*,\s*(?:"[^"]*"|\'[^\']*\')\s*\)')
TERNARY_TUPLE_RE = re.compile(r"(?:\?|:)\s*\[[^\]]*,")
COMMA_VAR_DECL_RE = re.compile(r",\s*var(?:ip)?\b")
BODY_VAR_DECL_RE = re.compile(r"^\s*var(?:ip)?\b")
SHORTTITLE_RE = re.compile(r'\bshorttitle\s*=\s*"([^"]*)"')
MAX_SHORTTITLE_LEN = 10
SECURITY_CALL_RE = re.compile(r"\brequest\.security(?:_lower_tf)?\s*\(")
SERIES_SENSITIVE_RE = re.compile(
    r"\b(ta\.[A-Za-z0-9_]+|request\.security_lower_tf|request\.security|timeframe\.change)\s*\("
)
FUNC_DECL_RE = re.compile(r"^(?:export\s+)?(?:method\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(.*\)\s*=>")
COND_START_RE = re.compile(r"^(?:if|else\s+if|else)\b")
LOOP_START_RE = re.compile(r"^(?:for|while)\b")
INPUT_ASSIGN_RE = re.compile(
    r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(input\.[A-Za-z0-9_]+)\s*\("
)
INDICATOR_LINE_RE = re.compile(r"^\s*((?:indicator|strategy)\s*\(.*\))\s*$")


@dataclass(frozen=True)
class LintIssue:
    """Represents a single lint error in a Pine Script file."""

    path: Path
    line: int | None
    message: str

    def format(self, repo_root: Path) -> str:
        """Render the issue as a concise `file:line: message` string."""
        try:
            rel = self.path.relative_to(repo_root).as_posix()
        except ValueError:
            rel = self.path.as_posix()
        loc = f"{rel}:{self.line}" if self.line is not None else rel
        return f"{loc}: {self.message}"


def strip_comments_and_strings(line: str, preserve_strings: bool = False) -> str:
    """Strip `//` comments and optionally replace string literal contents.

    Args:
        line: Single source line.
        preserve_strings: When True, keep string contents intact while removing `//` comments.

    Returns:
        Sanitized line text.
    """
    out: list[str] = []
    idx = 0
    length = len(line)
    in_quote: str | None = None
    escaped = False

    while idx < length:
        ch = line[idx]
        if in_quote is not None:
            out.append(ch if preserve_strings else " ")
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_quote:
                in_quote = None
            idx += 1
            continue

        if ch == "/" and idx + 1 < length and line[idx + 1] == "/":
            break
        if ch in ('"', "'"):
            in_quote = ch
            out.append(ch)
            idx += 1
            continue
        out.append(ch)
        idx += 1

    return "".join(out)


def extract_first_arg(line: str) -> str:
    """Extract the raw first argument expression from an `input.*(...)` line."""
    match = re.search(r"\binput\.[A-Za-z0-9_]+\s*\(", line)
    if match is None:
        raise ValueError(f"Missing input.*(...) in line: {line!r}")
    idx = match.end()
    length = len(line)
    while idx < length and line[idx].isspace():
        idx += 1
    start = idx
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
                    return line[start:idx].strip()
                depth -= 1
            elif ch == "," and depth == 0:
                return line[start:idx].strip()
        idx += 1

    raise ValueError(f"Unterminated input.*(...) in line: {line!r}")


def parse_pine_literal(raw: str) -> Any:
    """Parse a Pine scalar literal (`true`/`false`, number, or quoted string)."""
    if raw == "true":
        return True
    if raw == "false":
        return False
    if (raw.startswith('"') and raw.endswith('"')) or (
        raw.startswith("'") and raw.endswith("'")
    ):
        return bytes(raw[1:-1], "utf-8").decode("unicode_escape")
    try:
        return float(raw) if "." in raw else int(raw)
    except ValueError:
        return raw


def check_balanced_delimiters(lines: list[str], path: Path) -> list[LintIssue]:
    """Verify balanced `()` and `[]` across a Pine Script file."""
    issues: list[LintIssue] = []
    stack: list[tuple[str, int]] = []
    pairs = {")": "(", "]": "["}

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        for ch in code:
            if ch in ("(", "["):
                stack.append((ch, line_no))
            elif ch in (")", "]"):
                if not stack or stack[-1][0] != pairs[ch]:
                    issues.append(
                        LintIssue(path, line_no, f"Unmatched closing delimiter {ch!r}")
                    )
                    return issues
                stack.pop()

    if stack:
        ch, open_line = stack[-1]
        issues.append(LintIssue(path, open_line, f"Unclosed delimiter {ch!r}"))
    return issues


def check_series_and_blocks(lines: list[str], path: Path) -> list[LintIssue]:
    """Check `ta.*`/`timeframe.change()` in blocks and `request.security()` in loops/helpers.

    Pine Script v6 enables `dynamic_requests=true` by default, so top-level `if`/`else`
    gating of `request.security()` (e.g. skipping disabled SMT peers) is legal, whereas
    calling `request.security()` inside loops or user helpers, or calling `ta.*` /
    `timeframe.change()` inside any conditional/loop, remains forbidden.
    """
    issues: list[LintIssue] = []
    # Stack entries: (indent, kind, name) where kind in {"func", "cond", "loop"}
    block_stack: list[tuple[int, str, str]] = []
    paren_depth = 0

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            continue

        if paren_depth == 0:
            indent = len(code) - len(code.lstrip(" "))
            while block_stack and block_stack[-1][0] >= indent:
                block_stack.pop()

            func_match = FUNC_DECL_RE.match(stripped)
            if func_match is not None:
                block_stack.append((indent, "func", func_match.group(1)))
            elif LOOP_START_RE.match(stripped):
                block_stack.append((indent, "loop", "loop"))
            elif COND_START_RE.match(stripped):
                block_stack.append((indent, "cond", "cond"))

        for match in SERIES_SENSITIVE_RE.finditer(code):
            call_name = match.group(1)
            in_loop = any(kind == "loop" for _, kind, _ in block_stack)
            in_cond = any(kind == "cond" for _, kind, _ in block_stack)
            in_func = any(kind == "func" for _, kind, _ in block_stack)

            if call_name in ("request.security", "request.security_lower_tf"):
                if in_loop:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"{call_name}() inside loop block risks runtime/call-budget blowup",
                        )
                    )
                    continue
                if in_func:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"{call_name}() should not be nested inside user helper functions",
                        )
                    )
                    continue
                # Pine v6 dynamic_requests permits top-level `if`/`else` guards.
                continue

            if in_cond or in_loop:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Series-sensitive call '{call_name}()' inside conditional/loop block",
                    )
                )
                continue

            if paren_depth == 0 and block_stack:
                top_kind, top_name = block_stack[-1][1], block_stack[-1][2]
                if top_kind == "func" and top_name not in ALLOWED_TA_FUNCS:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Series-sensitive call '{call_name}()' inside helper '{top_name}()'",
                        )
                    )

        paren_depth += code.count("(") - code.count(")")
        if paren_depth < 0:
            paren_depth = 0

    return issues


def check_security_calls(lines: list[str], path: Path) -> list[LintIssue]:
    """Verify `request.security()` count <= 40 and no `lookahead_off` on HTF bias/IRL."""
    issues: list[LintIssue] = []
    sec_count = 0

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=True)
        matches = list(SECURITY_CALL_RE.finditer(code))
        if not matches:
            continue
        sec_count += len(matches)

        if (
            "f_htf_bias(" in code
            or "f_htf_irl_fvg(" in code
            or "f_htf_irl_of_step(" in code
            or "f_htf_bias_and_irl(" in code
            or "f_htf_bias_irl_gap(" in code
            or "f_daily_bundle(" in code
            or "f_htf_daily_bundle(" in code
        ) and ("barmerge.lookahead_off" in code):
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Forbidden lookahead=barmerge.lookahead_off on HTF bias/IRL helper",
                )
            )

    if sec_count > MAX_SECURITY_CALLS:
        issues.append(
            LintIssue(
                path,
                None,
                f"request.security() count {sec_count} exceeds TV Free limit "
                f"({MAX_SECURITY_CALLS})",
            )
        )
    return issues


GLOBAL_VAR_DECL_RE = re.compile(
    r"^(?:var\s+)?(?:(?:int|float|bool|string|color|line|label|box|table|[A-Z]\w*)\s+)?"
    r"([A-Za-z_][A-Za-z0-9_]*)\s*="
)
LOCAL_VAR_DECL_RE = re.compile(
    r"^(?:var\s+)?(?:int|float|bool|string|color|line|label|box|table|array<[^>]+>|[A-Z]\w*)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)\s*="
)
LOCAL_SHADOW_RE = re.compile(r"^(?:var\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=(?!=)")
TUPLE_DECL_RE = re.compile(r"^\[([^\]]+)\]\s*=")
FOR_LOOP_RE = re.compile(r"^for\s+([A-Za-z_][A-Za-z0-9_]*)\s*=")
SCALAR_MUT_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(?::=|\+=|-=|\*=|/=)")


def check_outer_scalar_mutations(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag illegal Pine v6 mutations of global scalar variables inside functions/methods."""
    issues: list[LintIssue] = []
    globals_var: set[str] = set()
    in_fn: str | None = None
    fn_locals: set[str] = set()

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            continue
        indent = len(code) - len(code.lstrip(" "))
        if indent == 0:
            in_fn = None
            fn_locals = set()
            fn_match = re.match(
                r"^(?:export\s+)?(?:method\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)\s*=>",
                stripped,
            )
            if fn_match is not None:
                in_fn = fn_match.group(1)
                for arg in fn_match.group(2).split(","):
                    parts = arg.strip().split()
                    if parts:
                        fn_locals.add(parts[-1].split("=")[0])
            else:
                g_match = GLOBAL_VAR_DECL_RE.match(stripped)
                if g_match is not None:
                    globals_var.add(g_match.group(1))
        elif in_fn is not None:
            loc_m = LOCAL_VAR_DECL_RE.match(stripped)
            if loc_m is not None:
                fn_locals.add(loc_m.group(1))
            shd_m = LOCAL_SHADOW_RE.match(stripped)
            if shd_m is not None:
                fn_locals.add(shd_m.group(1))
            tup_m = TUPLE_DECL_RE.match(stripped)
            if tup_m is not None:
                for var in tup_m.group(1).split(","):
                    fn_locals.add(var.strip())
            for_m = FOR_LOOP_RE.match(stripped)
            if for_m is not None:
                fn_locals.add(for_m.group(1))
            mut_m = SCALAR_MUT_RE.match(stripped)
            if mut_m is not None:
                var_name = mut_m.group(1)
                if var_name in globals_var and var_name not in fn_locals:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Illegal Pine v6 global scalar mutation '{var_name}' "
                            f"inside '{in_fn}()'",
                        )
                    )
    return issues


TOSTRING_FMT_RE = re.compile(r'\bstr\.tostring\s*\([^,]+,\s*"([^"]*)"\s*\)')
TRAILING_OP_RE = re.compile(r"(?:\+|\-|\*|/|and|or|\?|:)\s*$")


def check_multiline_indent(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag Pine v6 illegal multiple-of-4 continuation indents outside parentheses/brackets."""
    issues: list[LintIssue] = []
    delim_depth = 0
    prev_was_wrap = False
    stmt_indent = 0

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            prev_was_wrap = False
            continue

        indent = len(code) - len(code.lstrip(" "))
        if prev_was_wrap and delim_depth == 0:
            rel_indent = indent - stmt_indent
            if rel_indent > 0 and rel_indent % 4 == 0:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Pine v6 forbids multiple-of-4 continuation indent (+{rel_indent}) "
                        f"outside parentheses/brackets; wrap expression in (...)",
                    )
                )

        if not prev_was_wrap and delim_depth == 0:
            stmt_indent = indent

        delim_depth += code.count("(") + code.count("[") - code.count(")") - code.count("]")
        if delim_depth < 0:
            delim_depth = 0
        prev_was_wrap = delim_depth == 0 and bool(TRAILING_OP_RE.search(stripped))

    return issues


def check_tostring_formats(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag invalid DecimalFormat patterns in `str.tostring(val, "fmt")`."""
    issues: list[LintIssue] = []
    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=True)
        for match in TOSTRING_FMT_RE.finditer(code):
            fmt = match.group(1)
            if fmt.count(";") >= 2:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Invalid str.tostring() format {fmt!r}: DecimalFormat allows at most one ';'",
                    )
                )
            if re.search(r"[1-9]", fmt):
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Invalid str.tostring() format {fmt!r}: use '0' or '#', not digits 1-9",
                    )
                )
    return issues


TYPE_DECL_RE = re.compile(r"^\s*type\s+([A-Za-z_][A-Za-z0-9_]*)\b")
ARRAY_GET_EQ_RE = re.compile(
    r"\barray\.get\s*\(\s*([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?)\s*,[^)]*\)\s*(?:==|!=)"
    r"|(?:==|!=)\s*array\.get\s*\(\s*([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?)\s*,"
)
NON_UDT_DECL_RE = re.compile(
    r"^(?:var\s+)?(?:int|float|bool|string|color|line|label|box|table|array<[^>]+>|matrix<[^>]+>|map<[^>]+>)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)\b"
)


def check_udt_equality(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag illegal Pine v6 `==` / `!=` comparisons directly on UDT instances."""
    issues: list[LintIssue] = []
    udts: set[str] = set()
    for raw_line in lines:
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        t_match = TYPE_DECL_RE.match(code)
        if t_match is not None:
            udts.add(t_match.group(1))

    if not udts:
        return issues

    udt_alt = "|".join(sorted(udts, key=len, reverse=True))
    udt_arr_re = re.compile(rf"\barray<(?:{udt_alt})>\s+([A-Za-z_][A-Za-z0-9_]*)\b")
    udt_var_re = re.compile(rf"^(?:var\s+)?(?:{udt_alt})\s+([A-Za-z_][A-Za-z0-9_]*)\b")
    udt_param_re = re.compile(rf"^(?:{udt_alt})\s+([A-Za-z_][A-Za-z0-9_]*)\b")
    fn_sig_re = re.compile(
        r"^(?:export\s+)?(?:method\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)\s*=>"
    )

    udt_arrays: set[str] = set()
    udt_globals: set[str] = set()
    for raw_line in lines:
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        for arr_m in udt_arr_re.finditer(code):
            udt_arrays.add(arr_m.group(1))
        if code and not code[0].isspace():
            g_m = udt_var_re.match(code.strip())
            if g_m is not None:
                udt_globals.add(g_m.group(1))

    in_fn = False
    fn_udt_vars: set[str] = set()
    fn_shadow_vars: set[str] = set()

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            continue

        indent = len(code) - len(code.lstrip(" "))
        if indent == 0:
            fn_m = fn_sig_re.match(stripped)
            if fn_m is not None:
                in_fn = True
                fn_udt_vars = set()
                fn_shadow_vars = set()
                for arg in fn_m.group(2).split(","):
                    arg_s = arg.strip()
                    p_m = udt_param_re.match(arg_s)
                    if p_m is not None:
                        fn_udt_vars.add(p_m.group(1))
                    else:
                        parts = arg_s.split()
                        if parts:
                            fn_shadow_vars.add(parts[-1].split("=")[0])
            else:
                in_fn = False
                fn_udt_vars = set()
                fn_shadow_vars = set()
        elif in_fn:
            u_m = udt_var_re.match(stripped)
            if u_m is not None:
                fn_udt_vars.add(u_m.group(1))
            else:
                nu_m = NON_UDT_DECL_RE.match(stripped)
                if nu_m is not None:
                    fn_shadow_vars.add(nu_m.group(1))
                else:
                    sh_m = LOCAL_SHADOW_RE.match(stripped)
                    if sh_m is not None:
                        fn_shadow_vars.add(sh_m.group(1))

        flagged_line = False
        for ag_m in ARRAY_GET_EQ_RE.finditer(stripped):
            arr_expr = ag_m.group(1) or ag_m.group(2)
            arr_leaf = arr_expr.split(".")[-1]
            if arr_leaf in udt_arrays:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Illegal Pine v6 UDT comparison using '=='/'!=' on array.get({arr_expr}, ...); compare an ID field instead",
                    )
                )
                flagged_line = True
                break

        if flagged_line:
            continue

        active_udt_vars = (
            (udt_globals - fn_shadow_vars) | fn_udt_vars if in_fn else udt_globals
        )
        if active_udt_vars:
            var_alt = "|".join(re.escape(v) for v in sorted(active_udt_vars, key=len, reverse=True))
            udt_eq_re = re.compile(
                rf"(?<![.\w])({var_alt})\s*(?:==|!=)|(?:==|!=)\s*(?<![.\w])({var_alt})(?![.\w])"
            )
            eq_m = udt_eq_re.search(stripped)
            if eq_m is not None:
                var_name = eq_m.group(1) or eq_m.group(2)
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Illegal Pine v6 UDT comparison using '=='/'!=' on '{var_name}'; compare scalar fields or use na({var_name})",
                    )
                )

    return issues


CHAINED_FIELD_ASSIGN_RE = re.compile(r"\)\s*\.\s*[A-Za-z_][A-Za-z0-9_]*\s*(?::=|\+=|-=|\*=|/=)")
TOP_FUNC_DEF_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*\([^)]*\)\s*=>")
FUNC_CALL_RE = re.compile(r"(?<!\.)\b([A-Za-z_][A-Za-z0-9_]*)\s*\(")


def check_chained_assign_and_forward_calls(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag CE10137 chained field assignments (`).field :=`) and CE10271 forward function calls."""
    issues: list[LintIssue] = []
    func_defs: dict[str, int] = {}

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        if CHAINED_FIELD_ASSIGN_RE.search(code) is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Illegal Pine v6 chained field assignment (CE10137): assign object to a local variable first",
                )
            )
        def_m = TOP_FUNC_DEF_RE.match(code)
        if def_m is not None:
            func_defs.setdefault(def_m.group(1), line_no)

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        for call_m in FUNC_CALL_RE.finditer(code):
            fn = call_m.group(1)
            def_line = func_defs.get(fn)
            if def_line is not None and line_no < def_line:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        f"Forward call to '{fn}()' before its definition at line {def_line} (CE10271)",
                    )
                )

    return issues


DRAWING_CALL_RE = re.compile(r"\b(line\.new|label\.new|box\.new|table\.new|bgcolor)\s*\(")


def check_indicator_overlay_discipline(lines: list[str], path: Path) -> list[LintIssue]:
    """Verify `overlay=false` indicators tag every main-chart drawing with `force_overlay=true`."""
    issues: list[LintIssue] = []
    sanitized = [strip_comments_and_strings(raw, preserve_strings=False) for raw in lines]
    full_code = "\n".join(sanitized)

    decl_m = re.search(r"(?m)^\s*indicator\s*\([^)]*\)", full_code)
    if decl_m is None or "overlay=false" not in decl_m.group(0):
        issues.append(
            LintIssue(path, 1, "Indicator script MUST declare overlay=false for bottom-pane QT ribbon")
        )

    line_offsets: list[int] = []
    offset = 0
    for ln in sanitized:
        line_offsets.append(offset)
        offset += len(ln) + 1

    def offset_to_line(pos: int) -> int:
        lo, hi = 0, len(line_offsets) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if line_offsets[mid] <= pos:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi + 1

    qt_false_count = 0
    for m in DRAWING_CALL_RE.finditer(full_code):
        fn_name = m.group(1)
        idx = m.end() - 1
        depth = 0
        end_idx = idx
        while end_idx < len(full_code):
            ch = full_code[end_idx]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    break
            end_idx += 1
        call_src = full_code[m.start() : end_idx + 1]
        line_no = offset_to_line(m.start())
        has_true = re.search(r"\bforce_overlay\s*=\s*true\b", call_src) is not None
        has_false = re.search(r"\bforce_overlay\s*=\s*false\b", call_src) is not None
        if fn_name == "box.new" and has_false:
            qt_false_count += 1
            if qt_false_count > 1:
                issues.append(
                    LintIssue(
                        path,
                        line_no,
                        "Only the bottom-pane QT ribbon box.new() may use force_overlay=false",
                    )
                )
        elif not has_true:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    f"Main-chart {fn_name}() in overlay=false indicator MUST specify force_overlay=true",
                )
            )
    return issues


def check_forward_global_refs(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag global variables referenced inside a function before declaration (CE10272)."""
    issues: list[LintIssue] = []
    top_decl: dict[str, int] = {}
    funcs: list[tuple[str, int, set[str], list[tuple[int, str]]]] = []
    cur_fn: tuple[str, int, set[str], list[tuple[int, str]]] | None = None
    skip_kw = frozenset({"if", "for", "while", "switch", "type", "indicator", "strategy"})

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        if not code.strip():
            continue
        if not raw_line.startswith((" ", "\t")):
            cur_fn = None
            fn_m = re.match(r"^(?:export\s+)?(?:method\s+)?([A-Za-z_]\w*)\s*\(([^)]*)\)\s*=>", code)
            if fn_m is not None:
                params: set[str] = set()
                for part in fn_m.group(2).split(","):
                    lhs = part.strip().split("=")[0].strip()
                    toks = re.findall(r"[A-Za-z_]\w*", lhs)
                    if toks:
                        params.add(toks[-1])
                cur_fn = (fn_m.group(1), line_no, params, [])
                funcs.append(cur_fn)
                continue
            var_m = re.match(
                r"^(?:varip\s+|var\s+)?(?:(?:const|simple|series)\s+)?"
                r"(?:[A-Za-z_]\w*(?:<[^>]+>)?\s+)?([A-Za-z_]\w*)\s*=(?!=)",
                code,
            )
            if var_m is not None and var_m.group(1) not in skip_kw:
                top_decl.setdefault(var_m.group(1), line_no)
            tup_m = re.match(r"^\[([^\]]+)\]\s*=", code)
            if tup_m is not None:
                for ident in re.findall(r"[A-Za-z_]\w*", tup_m.group(1)):
                    top_decl.setdefault(ident, line_no)
        elif cur_fn is not None:
            cur_fn[3].append((line_no, code))

    for fn_name, start_line, params, body_lines in funcs:
        local_vars = set(params)
        for line_no, bcode in body_lines:
            stripped = bcode.strip()
            for loc_m in re.finditer(
                r"(?:^|,\s*)(?:var\s+)?(?:[A-Za-z_]\w*(?:<[^>]+>)?\s+)?([A-Za-z_]\w*)\s*=(?!=)",
                stripped,
            ):
                local_vars.add(loc_m.group(1))
            for_m = re.match(r"^for\s+(?:\[([^\]]+)\]|([A-Za-z_]\w*))\s+(?:=|in\b)", stripped)
            if for_m is not None:
                for ident in re.findall(r"[A-Za-z_]\w*", for_m.group(1) or for_m.group(2)):
                    local_vars.add(ident)
            lt_m = re.match(r"^\[([^\]]+)\]\s*=", stripped)
            if lt_m is not None:
                for ident in re.findall(r"[A-Za-z_]\w*", lt_m.group(1)):
                    local_vars.add(ident)
            for ref_m in re.finditer(r"(?<![.\w])([A-Za-z_]\w*)(?!\s*\()", bcode):
                ident = ref_m.group(1)
                if ident in local_vars:
                    continue
                after = bcode[ref_m.end() :].lstrip()
                if after.startswith("=") and not after.startswith("=="):
                    continue
                decl_line = top_decl.get(ident)
                if decl_line is not None and decl_line > start_line:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Forward global ref '{ident}' inside {fn_name}() (declared later at L{decl_line}, CE10272)",
                        )
                    )
    return issues


def check_stateful_funcs_in_loops(lines: list[str], path: Path) -> list[LintIssue]:
    """Flag stateful user functions (`var`/`varip` or `ta.*`/`timeframe.change`/`request.security*`) called in loops."""
    issues: list[LintIssue] = []
    stateful_funcs: set[str] = set()
    stateful_methods: set[str] = set()

    cur_fn: str | None = None
    cur_is_method = False
    paren_depth = 0

    for raw_line in lines:
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            continue
        if paren_depth == 0:
            indent = len(code) - len(code.lstrip(" "))
            if indent == 0:
                cur_fn = None
                cur_is_method = False
                fn_m = FUNC_DECL_RE.match(stripped)
                if fn_m is not None:
                    cur_fn = fn_m.group(1)
                    cur_is_method = bool(re.match(r"^(?:export\s+)?method\s+", stripped))
            elif cur_fn is not None:
                if (
                    BODY_VAR_DECL_RE.match(stripped) is not None
                    or COMMA_VAR_DECL_RE.search(stripped) is not None
                    or SERIES_SENSITIVE_RE.search(code) is not None
                ):
                    if cur_is_method:
                        stateful_methods.add(cur_fn)
                    else:
                        stateful_funcs.add(cur_fn)
        paren_depth += code.count("(") - code.count(")")
        if paren_depth < 0:
            paren_depth = 0

    if not stateful_funcs and not stateful_methods:
        return issues

    fn_call_re = (
        re.compile(
            rf"(?<!\.)\b({'|'.join(re.escape(f) for f in sorted(stateful_funcs, key=len, reverse=True))})\s*\("
        )
        if stateful_funcs
        else None
    )
    meth_call_re = (
        re.compile(
            rf"\.({'|'.join(re.escape(m) for m in sorted(stateful_methods, key=len, reverse=True))})\s*\("
        )
        if stateful_methods
        else None
    )

    block_stack: list[tuple[int, str]] = []
    paren_depth = 0

    for line_no, raw_line in enumerate(lines, start=1):
        code = strip_comments_and_strings(raw_line, preserve_strings=False)
        stripped = code.strip()
        if not stripped:
            continue
        if paren_depth == 0:
            indent = len(code) - len(code.lstrip(" "))
            while block_stack and block_stack[-1][0] >= indent:
                block_stack.pop()
            if FUNC_DECL_RE.match(stripped) is not None:
                block_stack.append((indent, "func"))
            elif LOOP_START_RE.match(stripped) is not None:
                block_stack.append((indent, "loop"))
            elif COND_START_RE.match(stripped) is not None:
                block_stack.append((indent, "cond"))

        if any(kind == "loop" for _, kind in block_stack):
            if fn_call_re is not None:
                for m in fn_call_re.finditer(code):
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Stateful user function '{m.group(1)}()' called inside loop block (shares single persistent state across iterations)",
                        )
                    )
            if meth_call_re is not None:
                for m in meth_call_re.finditer(code):
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Stateful user method '.{m.group(1)}()' called inside loop block (shares single persistent state across iterations)",
                        )
                    )

        paren_depth += code.count("(") - code.count(")")
        if paren_depth < 0:
            paren_depth = 0

    return issues


def lint_pine_file(path: Path) -> list[LintIssue]:
    """Run all file-level static checks on a single `.pine` file."""
    issues: list[LintIssue] = []
    raw_text = path.read_text(encoding="utf-8")
    if not raw_text.endswith("\n"):
        issues.append(LintIssue(path, None, "Missing trailing newline"))

    lines = raw_text.splitlines()
    if not lines or lines[0].strip() != "//@version=6":
        issues.append(LintIssue(path, 1, "Line 1 MUST be '//@version=6'"))

    issues.extend(check_balanced_delimiters(lines, path))
    issues.extend(check_security_calls(lines, path))
    issues.extend(check_series_and_blocks(lines, path))
    issues.extend(check_outer_scalar_mutations(lines, path))
    issues.extend(check_udt_equality(lines, path))
    issues.extend(check_chained_assign_and_forward_calls(lines, path))
    issues.extend(check_forward_global_refs(lines, path))
    issues.extend(check_stateful_funcs_in_loops(lines, path))
    issues.extend(check_multiline_indent(lines, path))
    issues.extend(check_tostring_formats(lines, path))

    is_ind_only = path.name in (
        "trigger_position.pine",
        "trigger_position_v66.pine",
        "mtf_trigger.pine",
        "mtf_trigger_v11.pine",
        "ict_map_mtf_v10.pine",
        "ob_vp_map_v10.pine",
    ) or path.parent.name in ("indicators", "maps")
    is_map_only = path.name in ("ict_map_mtf_v10.pine", "ob_vp_map_v10.pine") or path.parent.name == "maps"
    is_qt_pane_ind = (
        path.name
        in (
            "trigger_position.pine",
            "trigger_position_v66.pine",
            "mtf_trigger.pine",
            "mtf_trigger_v11.pine",
            "ict_map_mtf_v10.pine",
        )
        or path.parent.name == "indicators"
        or path.name.startswith("01_ict_map_mtf_")
    )
    is_overlay_map = path.name == "ob_vp_map_v10.pine" or path.name.startswith("02_ob_vp_map_")
    if is_qt_pane_ind:
        issues.extend(check_indicator_overlay_discipline(lines, path))
    elif is_overlay_map:
        decl, _ = extract_inputs_and_indicator(path)
        if "overlay=true" not in (decl or ""):
            issues.append(LintIssue(path, 1, "OB + VP Pure Map script MUST declare overlay=true"))
    for line_no, raw_line in enumerate(lines, start=1):
        code_no_str = strip_comments_and_strings(raw_line, preserve_strings=False)
        if is_ind_only and re.search(r"\bstrategy\.", code_no_str):
            issues.append(
                LintIssue(path, line_no, "Indicator script MUST NOT contain strategy.* calls")
            )
        if is_map_only:
            for tok in MAP_FORBIDDEN_TOKENS:
                if tok in raw_line:
                    issues.append(
                        LintIssue(
                            path,
                            line_no,
                            f"Pure map script MUST NOT contain order-plan token {tok!r}",
                        )
                    )
        dep_match = DEPRECATED_V5_RE.search(code_no_str)
        if dep_match is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    f"Deprecated Pine v4/v5 function '{dep_match.group(1)}()' found",
                )
            )
        inv_match = INVALID_BUILTIN_RE.search(code_no_str)
        if inv_match is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    f"Non-existent Pine v6 built-in '{inv_match.group(1)}()' found (CE10271)",
                )
            )
        if NZ_BOOL_RE.search(code_no_str) is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Pine v6 forbids nz() with bool replacement (CE10123); bool cannot be na",
                )
            )
        if TERNARY_TUPLE_RE.search(code_no_str) is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Pine v6 forbids ternary returning tuples (CE10163); use `if` or `switch`",
                )
            )
        if COMMA_VAR_DECL_RE.search(code_no_str) is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Comma-chained 'var'/'varip' declaration; split onto one declaration per line",
                )
            )
        code_with_str = strip_comments_and_strings(raw_line, preserve_strings=True)
        if NZ_STRING_RE.search(code_with_str) is not None:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    "Pine v6 forbids nz() with string replacement; use `na(s) ? \"\" : s`",
                )
            )
        st_match = SHORTTITLE_RE.search(code_with_str)
        if st_match is not None and len(st_match.group(1)) > MAX_SHORTTITLE_LEN:
            issues.append(
                LintIssue(
                    path,
                    line_no,
                    f"shorttitle {st_match.group(1)!r} is {len(st_match.group(1))} chars "
                    f"(max {MAX_SHORTTITLE_LEN})",
                )
            )

    return issues


def extract_inputs_and_indicator(path: Path) -> tuple[str | None, dict[str, Any]]:
    """Extract `indicator(...)` line and `var = input.*(defval, ...)` mappings."""
    indicator_decl: str | None = None
    inputs: dict[str, Any] = {}

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        code = strip_comments_and_strings(raw_line, preserve_strings=True).strip()
        if not code:
            continue
        if indicator_decl is None:
            ind_match = INDICATOR_LINE_RE.match(code)
            if ind_match is not None:
                indicator_decl = ind_match.group(1)
                continue
        inp_match = INPUT_ASSIGN_RE.match(code)
        if inp_match is not None:
            var_name = inp_match.group(1)
            inputs[var_name] = parse_pine_literal(extract_first_arg(code))

    return indicator_decl, inputs


def values_equal(pine_val: Any, yaml_val: Any) -> bool:
    """Compare a parsed Pine literal against a YAML value (int/float tolerant)."""
    if isinstance(pine_val, bool) or isinstance(yaml_val, bool):
        return type(pine_val) is type(yaml_val) and pine_val == yaml_val
    if isinstance(pine_val, (int, float)) and isinstance(yaml_val, (int, float)):
        return abs(float(pine_val) - float(yaml_val)) < 1e-9
    return pine_val == yaml_val


def lint_pair_consistency(repo_root: Path, pair_dir: Path) -> list[LintIssue]:
    """Run pair-specific NASDAQ safety checks and preset/session parity checks."""
    issues: list[LintIssue] = []
    pair = pair_dir.name
    preset_path = pair_dir / "preset.yaml"
    compass_path = pair_dir / f"01_compass_{pair}.pine"
    compass_v4_path = pair_dir / f"01_compass_{pair}_v4.pine"
    trigger_path = pair_dir / "indicators" / f"01_trigger_single_{pair}.pine"
    trigger_v66_path = pair_dir / "indicators" / f"01_trigger_single_{pair}_v66.pine"
    mtf_trigger_path = pair_dir / "indicators" / f"02_trigger_mtf_{pair}.pine"
    mtf_trigger_v11_path = pair_dir / "indicators" / f"02_trigger_mtf_{pair}_v11.pine"
    ict_map_v10_path = pair_dir / "maps" / f"01_ict_map_mtf_{pair}_v10.pine"
    ob_vp_map_v10_path = pair_dir / "maps" / f"02_ob_vp_map_{pair}_v10.pine"

    if pair == "nasdaq":
        for pine_path in sorted(pair_dir.rglob("*.pine")):
            for line_no, raw_line in enumerate(
                pine_path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                code = strip_comments_and_strings(raw_line, preserve_strings=True)
                if "XAGUSD" in code:
                    issues.append(
                        LintIssue(
                            pine_path,
                            line_no,
                            "NASDAQ bundle MUST NOT reference XAGUSD",
                        )
                    )
                if "CME_MINI:" in code:
                    issues.append(
                        LintIssue(
                            pine_path,
                            line_no,
                            "NASDAQ bundle MUST NOT default to 10m-delayed CME_MINI: futures",
                        )
                    )

    if not preset_path.is_file():
        issues.append(LintIssue(preset_path, None, "Missing preset.yaml for pair"))
        return issues

    preset = yaml.safe_load(preset_path.read_text(encoding="utf-8"))
    if not isinstance(preset, dict):
        issues.append(LintIssue(preset_path, None, "Invalid YAML mapping in preset.yaml"))
        return issues

    compass_decl, compass_inputs = extract_inputs_and_indicator(compass_path)
    trigger_decl, trigger_inputs = extract_inputs_and_indicator(trigger_path)
    backtest_path = pair_dir / "strategies" / f"01_backtest_single_{pair}.pine"
    mtf_backtest_path = pair_dir / "strategies" / f"02_backtest_mtf_{pair}.pine"
    expected_compass_st = {"xauusd": "XAU.Comp", "nasdaq": "NQ.Comp"}
    expected_compass_v4_st = {"xauusd": "XAU.Comp4", "nasdaq": "NQ.Comp4"}
    expected_trig_st = {"xauusd": "XAU.Trig", "nasdaq": "NQ.Trig"}
    expected_trig_v66_st = {"xauusd": "XAU.Tr66", "nasdaq": "NQ.Tr66"}
    expected_mtf_trig_st = {"xauusd": "XAU.MTF.I", "nasdaq": "NQ.MTF.I"}
    expected_mtf_trig_v11_st = {"xauusd": "XAU.M11", "nasdaq": "NQ.M11"}
    expected_ict_map_v10_st = {"xauusd": "XAU.Map10", "nasdaq": "NQ.Map10"}
    expected_ob_vp_map_v10_st = {"xauusd": "XAU.OBVP", "nasdaq": "NQ.OBVP"}
    expected_bt_shorttitles = {"xauusd": "XAU.BT", "nasdaq": "NQ.BT"}
    expected_mtf_shorttitles = {"xauusd": "XAU.MTF", "nasdaq": "NQ.MTF"}

    for label, pine_path, decl, inputs, section, st_map in (
        ("compass", compass_path, compass_decl, compass_inputs, preset.get("compass", {}), expected_compass_st),
        ("trigger", trigger_path, trigger_decl, trigger_inputs, preset.get("trigger", {}), expected_trig_st),
    ):
        if not isinstance(section, dict):
            issues.append(LintIssue(preset_path, None, f"Missing '{label}' mapping"))
            continue
        exp_st = st_map.get(pair)
        if exp_st is not None:
            st_m = SHORTTITLE_RE.search(decl or "")
            if st_m is None or st_m.group(1) != exp_st:
                issues.append(
                    LintIssue(pine_path, None, f"Expected shorttitle {exp_st!r} in indicator() declaration")
                )
        expected_decl = section.get("indicator_decl")
        if expected_decl is not None and decl != expected_decl:
            issues.append(
                LintIssue(
                    pine_path,
                    None,
                    f"indicator() declaration does not match preset.yaml {label}.indicator_decl",
                )
            )
        for key, expected_val in section.items():
            if key == "indicator_decl":
                continue
            if label == "trigger" and key in INDICATOR_EXCLUDED_GATE_KEYS:
                continue
            if key not in inputs:
                issues.append(
                    LintIssue(pine_path, None, f"Missing input '{key}' required by preset.yaml")
                )
            elif not values_equal(inputs[key], expected_val):
                issues.append(
                    LintIssue(
                        pine_path,
                        None,
                        f"Input '{key}'={inputs[key]!r} mismatches expected ({expected_val!r})",
                    )
                )
        if label == "trigger":
            for gk_key in INDICATOR_EXCLUDED_GATE_KEYS:
                if gk_key in inputs:
                    issues.append(
                        LintIssue(
                            pine_path,
                            None,
                            f"Indicator bundle MUST NOT contain Gatekeeper input '{gk_key}'",
                        )
                    )

    for bundle_path, st_map, skip_extend, is_ind_bundle, is_map_bundle in (
        (trigger_v66_path, expected_trig_v66_st, False, True, False),
        (mtf_trigger_path, expected_mtf_trig_st, False, True, False),
        (mtf_trigger_v11_path, expected_mtf_trig_v11_st, False, True, False),
        (ict_map_v10_path, expected_ict_map_v10_st, False, True, True),
        (backtest_path, expected_bt_shorttitles, True, False, False),
        (mtf_backtest_path, expected_mtf_shorttitles, True, False, False),
    ):
        if not bundle_path.is_file():
            issues.append(LintIssue(bundle_path, None, "Missing generated pair bundle"))
            continue
        if isinstance(preset.get("trigger"), dict):
            bt_decl, bt_inputs = extract_inputs_and_indicator(bundle_path)
            exp_overlay = "overlay=false" if is_ind_bundle else "overlay=true"
            if exp_overlay not in (bt_decl or ""):
                issues.append(
                    LintIssue(
                        bundle_path,
                        None,
                        f"Expected {exp_overlay} in declaration",
                    )
                )
            exp_st = st_map.get(pair)
            if exp_st is not None:
                st_match = SHORTTITLE_RE.search(bt_decl or "")
                if st_match is None or st_match.group(1) != exp_st:
                    issues.append(
                        LintIssue(
                            bundle_path,
                            None,
                            f"Expected shorttitle {exp_st!r} in declaration",
                        )
                    )
            for key, expected_val in preset["trigger"].items():
                if key == "indicator_decl" or (skip_extend and key == "extend_bars"):
                    continue
                if is_ind_bundle and key in INDICATOR_EXCLUDED_GATE_KEYS:
                    continue
                if is_map_bundle and key in MAP_EXCLUDED_EXEC_KEYS:
                    continue
                if key not in bt_inputs:
                    issues.append(
                        LintIssue(
                            bundle_path,
                            None,
                            f"Missing input '{key}' required by preset.yaml trigger section",
                        )
                    )
                elif not values_equal(bt_inputs[key], expected_val):
                    issues.append(
                        LintIssue(
                            bundle_path,
                            None,
                            f"Input '{key}'={bt_inputs[key]!r} mismatches expected ({expected_val!r})",
                        )
                    )
            if is_ind_bundle:
                for gk_key in INDICATOR_EXCLUDED_GATE_KEYS:
                    if gk_key in bt_inputs:
                        issues.append(
                            LintIssue(
                                bundle_path,
                                None,
                                f"Indicator bundle MUST NOT contain Gatekeeper input '{gk_key}'",
                            )
                        )
            if is_map_bundle:
                for ex_key in MAP_EXCLUDED_EXEC_KEYS:
                    if ex_key in bt_inputs:
                        issues.append(
                            LintIssue(
                                bundle_path,
                                None,
                                f"Pure map bundle MUST NOT contain entry/SL/TP input '{ex_key}'",
                            )
                        )
            parity_keys = SHARED_SESSION_KEYS if is_ind_bundle else (SHARED_GATE_KEYS + SHARED_SESSION_KEYS)
            for key in parity_keys:
                if key in compass_inputs and key in bt_inputs:
                    if not values_equal(compass_inputs[key], bt_inputs[key]):
                        issues.append(
                            LintIssue(
                                bundle_path,
                                None,
                                f"Compass vs Bundle mismatch on '{key}': "
                                f"{compass_inputs[key]!r} vs {bt_inputs[key]!r}",
                            )
                        )

    if not ob_vp_map_v10_path.is_file():
        issues.append(LintIssue(ob_vp_map_v10_path, None, "Missing generated pair bundle"))
    elif isinstance(preset.get("trigger"), dict):
        ob_decl, ob_inputs = extract_inputs_and_indicator(ob_vp_map_v10_path)
        if "overlay=true" not in (ob_decl or ""):
            issues.append(LintIssue(ob_vp_map_v10_path, None, "Expected overlay=true in declaration"))
        exp_ob_st = expected_ob_vp_map_v10_st.get(pair)
        if exp_ob_st is not None:
            ob_st_m = SHORTTITLE_RE.search(ob_decl or "")
            if ob_st_m is None or ob_st_m.group(1) != exp_ob_st:
                issues.append(
                    LintIssue(ob_vp_map_v10_path, None, f"Expected shorttitle {exp_ob_st!r} in declaration")
                )
        for key in OB_VP_MAP_PRESET_KEYS:
            expected_val = preset["trigger"].get(key)
            if expected_val is None:
                continue
            if key not in ob_inputs:
                issues.append(
                    LintIssue(
                        ob_vp_map_v10_path,
                        None,
                        f"Missing input '{key}' required by preset.yaml trigger section",
                    )
                )
            elif not values_equal(ob_inputs[key], expected_val):
                issues.append(
                    LintIssue(
                        ob_vp_map_v10_path,
                        None,
                        f"Input '{key}'={ob_inputs[key]!r} mismatches expected ({expected_val!r})",
                    )
                )

    if not compass_v4_path.is_file():
        issues.append(LintIssue(compass_v4_path, None, "Missing generated pair bundle"))
    elif isinstance(preset.get("compass"), dict):
        c4_decl, c4_inputs = extract_inputs_and_indicator(compass_v4_path)
        if "overlay=true" not in (c4_decl or ""):
            issues.append(LintIssue(compass_v4_path, None, "Expected overlay=true in declaration"))
        exp_c4_st = expected_compass_v4_st.get(pair)
        if exp_c4_st is not None:
            c4_st_m = SHORTTITLE_RE.search(c4_decl or "")
            if c4_st_m is None or c4_st_m.group(1) != exp_c4_st:
                issues.append(
                    LintIssue(compass_v4_path, None, f"Expected shorttitle {exp_c4_st!r} in declaration")
                )
        for key, expected_val in preset["compass"].items():
            if key == "indicator_decl":
                continue
            if key not in c4_inputs:
                issues.append(
                    LintIssue(compass_v4_path, None, f"Missing input '{key}' required by preset.yaml compass section")
                )
            elif not values_equal(c4_inputs[key], expected_val):
                issues.append(
                    LintIssue(
                        compass_v4_path,
                        None,
                        f"Input '{key}'={c4_inputs[key]!r} mismatches expected ({expected_val!r})",
                    )
                )
        for key in SHARED_GATE_KEYS + SHARED_SESSION_KEYS:
            if key in compass_inputs and key in c4_inputs:
                if not values_equal(compass_inputs[key], c4_inputs[key]):
                    issues.append(
                        LintIssue(
                            compass_v4_path,
                            None,
                            f"Compass v3 vs v4 mismatch on '{key}': {compass_inputs[key]!r} vs {c4_inputs[key]!r}",
                        )
                    )

    for key in SHARED_SESSION_KEYS:
        if key in compass_inputs and key in trigger_inputs:
            if not values_equal(compass_inputs[key], trigger_inputs[key]):
                issues.append(
                    LintIssue(
                        trigger_path,
                        None,
                        f"Compass vs Trigger mismatch on '{key}': "
                        f"{compass_inputs[key]!r} vs {trigger_inputs[key]!r}",
                    )
                )

    return issues


def discover_pine_files(repo_root: Path) -> list[Path]:
    """Return sorted list of `.pine` files under `core/`, `pairs/**/`, and `backtest/`."""
    files: list[Path] = []
    files.extend((repo_root / "core").glob("*.pine"))
    files.extend((repo_root / "pairs").rglob("*.pine"))
    files.extend((repo_root / "backtest").glob("*.pine"))
    return sorted(set(files))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description="Static linter for Pine Script v6 files.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint; returns 0 when all checks pass and 1 on any lint error."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args(argv)
    repo_root: Path = args.root.resolve()

    pine_files = discover_pine_files(repo_root)
    if not pine_files:
        LOGGER.error("No .pine files found under %s", repo_root)
        return 1

    issues: list[LintIssue] = []
    for pine_path in pine_files:
        issues.extend(lint_pine_file(pine_path))

    for pair_dir in sorted((repo_root / "pairs").iterdir()):
        if pair_dir.is_dir():
            issues.extend(lint_pair_consistency(repo_root, pair_dir))

    if issues:
        for issue in issues:
            LOGGER.error("%s", issue.format(repo_root))
        LOGGER.error("Lint FAILED: %d issue(s) across %d file(s).", len(issues), len(pine_files))
        return 1

    LOGGER.info("Lint PASSED: %d Pine Script file(s) clean.", len(pine_files))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
