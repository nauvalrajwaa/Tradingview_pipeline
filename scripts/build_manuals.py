#!/usr/bin/env python3
"""Reproducible HTML-to-PDF manual builder for XAUUSD and NASDAQ TradingView scripts.

Reads each script folder's 2-part Indonesian Markdown manuals under ``manuals/``,
converts them to styled A4 HTML with inline color swatches and provenance headers,
and renders publication-grade PDFs via headless Chrome.
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import html
import logging
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import markdown

LOGGER = logging.getLogger("build_manuals")

REPO_ROOT = Path(__file__).resolve().parent.parent
MANUALS_DIR = REPO_ROOT / "manuals"

HEX_IN_CODE_RE = re.compile(
    r"<code>([^<]*#([0-9a-fA-F]{6})(?:[0-9a-fA-F]{2})?[^<]*)</code>"
)


@dataclasses.dataclass(frozen=True)
class PairTheme:
    """Visual color palette for a pair's PDF manual."""

    primary: str
    accent: str
    tint: str
    border: str
    badge_text: str


@dataclasses.dataclass(frozen=True)
class ManualSpec:
    """Build specification for one combined script manual PDF."""

    pair_key: str
    pair_label: str
    script_dir: str
    pdf_filename: str
    title: str
    subtitle: str
    bundle_paths: tuple[str, ...]
    version_label: str
    input_summary: str
    theme: PairTheme


XAU_THEME = PairTheme(
    primary="#92400e",
    accent="#b45309",
    tint="#fef3c7",
    border="#f59e0b",
    badge_text="#78350f",
)

NQ_THEME = PairTheme(
    primary="#1e3a8a",
    accent="#1d4ed8",
    tint="#eff6ff",
    border="#3b82f6",
    badge_text="#1e3a8a",
)

MANUAL_SPECS: tuple[ManualSpec, ...] = (
    ManualSpec(
        pair_key="xauusd",
        pair_label="XAUUSD (Gold — FX:XAUUSD)",
        script_dir="01_compass",
        pdf_filename="XAUUSD_01_Compass_Manual.pdf",
        title="Manual Pengguna — XAUUSD 01 Compass",
        subtitle="Peta Makro Harian, Gatekeeper Akun Funded, Kill Zones, PO3 & ERL",
        bundle_paths=("pairs/xauusd/01_compass_xauusd.pine",),
        version_label="Compass v3 (XAU.Comp) • overlay=true",
        input_summary="64 Input (4 Grup Settings)",
        theme=XAU_THEME,
    ),
    ManualSpec(
        pair_key="xauusd",
        pair_label="XAUUSD (Gold — FX:XAUUSD)",
        script_dir="02_trigger",
        pdf_filename="XAUUSD_02_Trigger_Manual.pdf",
        title="Manual Pengguna — XAUUSD 02 Trigger (Single & MTF)",
        subtitle="Eksekusi Live ICT + Pair SMT (FX:XAGUSD), Pure Swing SL & Sub-Pane QT",
        bundle_paths=(
            "pairs/xauusd/indicators/01_trigger_single_xauusd.pine",
            "pairs/xauusd/indicators/02_trigger_mtf_xauusd.pine",
        ),
        version_label="Trigger Single v6.5 (XAU.Trig) & MTF Trigger v1.0 (XAU.MTF.I) • overlay=false + force_overlay=true",
        input_summary="164 Input Unik (150 Single ∪ 150 MTF)",
        theme=XAU_THEME,
    ),
    ManualSpec(
        pair_key="nasdaq",
        pair_label="NASDAQ (US100 — OANDA:NAS100USD)",
        script_dir="01_compass",
        pdf_filename="NASDAQ_01_Compass_Manual.pdf",
        title="Manual Pengguna — NASDAQ 01 Compass",
        subtitle="Peta Makro Indeks AS, Gatekeeper Akun Funded, Macros, Prev RTH & ERL",
        bundle_paths=("pairs/nasdaq/01_compass_nasdaq.pine",),
        version_label="Compass v3 (NQ.Comp) • overlay=true",
        input_summary="64 Input (4 Grup Settings)",
        theme=NQ_THEME,
    ),
    ManualSpec(
        pair_key="nasdaq",
        pair_label="NASDAQ (US100 — OANDA:NAS100USD)",
        script_dir="02_trigger",
        pdf_filename="NASDAQ_02_Trigger_Manual.pdf",
        title="Manual Pengguna — NASDAQ 02 Trigger (Single & MTF)",
        subtitle="Eksekusi Live ICT + GxT Triad SMT (NAS100 + SPX500 + US30), Smooth ATR & Sub-Pane QT",
        bundle_paths=(
            "pairs/nasdaq/indicators/01_trigger_single_nasdaq.pine",
            "pairs/nasdaq/indicators/02_trigger_mtf_nasdaq.pine",
        ),
        version_label="Trigger Single v6.5 (NQ.Trig) & MTF Trigger v1.0 (NQ.MTF.I) • overlay=false + force_overlay=true",
        input_summary="164 Input Unik (150 Single ∪ 150 MTF)",
        theme=NQ_THEME,
    ),
)


def find_chrome_binary() -> Path:
    """Locate a Google Chrome or Chromium executable without hardcoded user paths."""
    for candidate in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        found = shutil.which(candidate)
        if found:
            return Path(found)

    mac_app = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if mac_app.is_file():
        return mac_app

    raise FileNotFoundError(
        "Google Chrome / Chromium binary not found in PATH or /Applications."
    )


def get_git_short_hash() -> str:
    """Return the current git short commit hash, or 'unknown' outside a git repo."""
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        return proc.stdout.strip() or "unknown"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


def inject_color_swatches(html_fragment: str) -> str:
    """Inject inline color preview dots right before hex color codes inside <code>."""

    def _replace(match: re.Match[str]) -> str:
        inner = match.group(1)
        hex6 = match.group(2)
        return (
            f'<span class="swatch" style="background:#{hex6}" '
            f'aria-hidden="true"></span><code>{inner}</code>'
        )

    return HEX_IN_CODE_RE.sub(_replace, html_fragment)


def render_markdown_part(md_path: Path) -> str:
    """Read a Markdown file and convert it to HTML with tables and color swatches."""
    if not md_path.is_file():
        raise FileNotFoundError(f"Missing required manual Markdown file: {md_path}")
    raw_text = md_path.read_text(encoding="utf-8")
    body = markdown.markdown(
        raw_text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html",
    )
    return inject_color_swatches(body)


def build_css(spec: ManualSpec) -> str:
    """Generate A4 print-ready CSS tuned for dense Indonesian technical tables."""
    t = spec.theme
    footer_label = spec.title.replace('"', '\\"')
    return f"""
:root {{
  --accent-dark: {t.primary};
  --accent-mid: {t.accent};
  --accent-tint: {t.tint};
  --accent-border: {t.border};
  --badge-text: {t.badge_text};
}}

@page {{
  size: A4;
  margin: 12mm 10mm 14mm 10mm;
  @bottom-left {{
    content: "{footer_label}";
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 7.5pt;
    color: #64748b;
  }}
  @bottom-right {{
    content: "Halaman " counter(page) " / " counter(pages);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 7.5pt;
    color: #64748b;
  }}
}}

* {{
  box-sizing: border-box;
}}

html, body {{
  margin: 0;
  padding: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  font-size: 9pt;
  line-height: 1.42;
  color: #1e293b;
  background: #ffffff;
}}

.cover-header {{
  border: 1.5px solid var(--accent-border);
  border-top: 5px solid var(--accent-dark);
  border-radius: 6px;
  background: linear-gradient(180deg, var(--accent-tint) 0%, #ffffff 62%);
  padding: 12px 14px;
  margin-bottom: 12px;
  break-inside: avoid;
}}

.cover-badge {{
  display: inline-block;
  font-size: 7.5pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--badge-text);
  background: var(--accent-tint);
  border: 1px solid var(--accent-border);
  border-radius: 4px;
  padding: 2px 7px;
  margin-bottom: 6px;
}}

.cover-title {{
  font-size: 16pt;
  font-weight: 800;
  color: var(--accent-dark);
  margin: 0 0 3px 0;
  line-height: 1.2;
}}

.cover-subtitle {{
  font-size: 9.5pt;
  color: #475569;
  margin: 0 0 9px 0;
}}

.provenance-grid {{
  width: 100%;
  border-collapse: collapse;
  font-size: 7.6pt;
  margin: 0;
}}

.provenance-grid td {{
  border: 1px solid #cbd5e1;
  padding: 3px 6px;
  background: #ffffff;
}}

.provenance-grid td.prov-lbl {{
  width: 18%;
  font-weight: 700;
  color: #334155;
  background: #f8fafc;
}}

.part-break {{
  page-break-before: always;
  break-before: page;
}}

h1, h2, h3, h4 {{
  color: var(--accent-dark);
  margin-top: 12px;
  margin-bottom: 5px;
  line-height: 1.25;
  break-after: avoid;
  page-break-after: avoid;
}}

h1 {{
  font-size: 13.5pt;
  border-bottom: 2px solid var(--accent-mid);
  padding-bottom: 3px;
}}

h2 {{
  font-size: 11pt;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 2px;
}}

h3 {{
  font-size: 9.8pt;
  color: #0f172a;
}}

h4 {{
  font-size: 9pt;
  color: var(--accent-mid);
}}

p {{
  margin: 4px 0 7px 0;
}}

ul, ol {{
  margin: 4px 0 8px 0;
  padding-left: 18px;
}}

li {{
  margin-bottom: 2.5px;
}}

blockquote {{
  margin: 6px 0 8px 0;
  padding: 6px 10px;
  border-left: 3.5px solid var(--accent-mid);
  background: #f8fafc;
  color: #334155;
  font-size: 8.4pt;
  break-inside: avoid;
}}

blockquote p {{
  margin: 0;
}}

hr {{
  border: none;
  border-top: 1px solid #e2e8f0;
  margin: 9px 0;
}}

table {{
  width: 100%;
  border-collapse: collapse;
  table-layout: auto;
  font-size: 7.6pt;
  line-height: 1.32;
  margin: 5px 0 11px 0;
}}

thead {{
  display: table-header-group;
}}

tr {{
  break-inside: avoid;
  page-break-inside: avoid;
}}

th, td {{
  border: 1px solid #cbd5e1;
  padding: 3.5px 5px;
  text-align: left;
  vertical-align: top;
}}

th {{
  background: var(--accent-dark);
  color: #ffffff;
  font-weight: 600;
  overflow-wrap: normal;
  word-break: normal;
}}

td {{
  overflow-wrap: break-word;
  word-break: normal;
}}

tbody tr:nth-child(even) {{
  background: #f8fafc;
}}

code {{
  font-family: "SF Mono", Menlo, Monaco, Consolas, monospace;
  font-size: 7.1pt;
  color: #0f172a;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  border-radius: 3px;
  padding: 0.5px 3px;
  overflow-wrap: break-word;
}}

pre {{
  background: #0f172a;
  color: #f8fafc;
  padding: 7px 9px;
  border-radius: 5px;
  font-size: 7.5pt;
  line-height: 1.35;
  overflow-wrap: anywhere;
  white-space: pre-wrap;
  break-inside: avoid;
}}

pre code {{
  background: transparent;
  border: none;
  color: inherit;
  padding: 0;
}}

.swatch {{
  display: inline-block;
  width: 7.5pt;
  height: 7.5pt;
  border-radius: 2px;
  border: 1px solid rgba(15, 23, 42, 0.35);
  vertical-align: -1pt;
  margin-right: 3px;
}}

a {{
  color: var(--accent-mid);
  text-decoration: none;
}}
"""


def build_html_document(spec: ManualSpec, git_hash: str, build_date: str) -> str:
    """Assemble the full HTML5 document combining both Markdown parts."""
    folder = MANUALS_DIR / spec.pair_key / spec.script_dir
    part1_html = render_markdown_part(folder / "01_panduan_dan_anotasi.md")
    part2_html = render_markdown_part(folder / "02_opsi_dan_kalibrasi.md")

    bundle_html = "<br>".join(f"<code>{html.escape(p)}</code>" for p in spec.bundle_paths)
    css = build_css(spec)

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>{html.escape(spec.title)}</title>
  <style>{css}</style>
</head>
<body>
  <header class="cover-header">
    <div class="cover-badge">{html.escape(spec.pair_label)}</div>
    <h1 class="cover-title" style="border:none;padding:0;">{html.escape(spec.title)}</h1>
    <p class="cover-subtitle">{html.escape(spec.subtitle)}</p>
    <table class="provenance-grid">
      <tbody>
        <tr>
          <td class="prov-lbl">Bundle Pine v6</td>
          <td>{bundle_html}</td>
          <td class="prov-lbl">Versi &amp; Mode</td>
          <td>{html.escape(spec.version_label)}</td>
        </tr>
        <tr>
          <td class="prov-lbl">Cakupan Input</td>
          <td>{html.escape(spec.input_summary)}</td>
          <td class="prov-lbl">Build / Commit</td>
          <td><code>{html.escape(build_date)}</code> &bull; Git <code>{html.escape(git_hash)}</code></td>
        </tr>
      </tbody>
    </table>
  </header>

  <main>
    <section class="part-one">
      {part1_html}
    </section>
    <div class="part-break"></div>
    <section class="part-two">
      {part2_html}
    </section>
  </main>
</body>
</html>
"""


def render_pdf(chrome_bin: Path, spec: ManualSpec, git_hash: str, build_date: str) -> Path:
    """Render one manual HTML document into its target PDF inside a temp dir."""
    out_pdf = MANUALS_DIR / spec.pair_key / spec.script_dir / spec.pdf_filename
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    html_text = build_html_document(spec, git_hash=git_hash, build_date=build_date)

    with tempfile.TemporaryDirectory(prefix="tv_manual_") as tmp_dir:
        tmp_path = Path(tmp_dir)
        html_file = tmp_path / "manual.html"
        html_file.write_text(html_text, encoding="utf-8")

        cmd = [
            str(chrome_bin),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_pdf}",
            html_file.as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0 or not out_pdf.is_file() or out_pdf.stat().st_size == 0:
            raise RuntimeError(
                f"Chrome PDF generation failed for {out_pdf.name} "
                f"(exit={proc.returncode}): {proc.stderr.strip()}"
            )

    return out_pdf


def main() -> int:
    """Build all 4 pair/script PDF manuals reproducibly."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )
    chrome_bin = find_chrome_binary()
    git_hash = get_git_short_hash()
    build_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    LOGGER.info("Using Chrome binary: %s", chrome_bin)
    LOGGER.info("Generating %d PDF manuals (git=%s)...", len(MANUAL_SPECS), git_hash)

    for spec in MANUAL_SPECS:
        pdf_path = render_pdf(chrome_bin, spec, git_hash=git_hash, build_date=build_date)
        size_kb = pdf_path.stat().st_size / 1024.0
        LOGGER.info("Built %s (%.1f KB)", pdf_path.relative_to(REPO_ROOT), size_kb)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
