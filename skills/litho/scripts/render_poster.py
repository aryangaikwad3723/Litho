#!/usr/bin/env python3
"""Render an HTML poster to high-res PNG, print PDF, and a 3-distance squint QA sheet.

Uses Playwright when available, or falls back to system headless Chromium/Edge/Chrome
with zero third-party Python dependencies.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


BROWSER_CANDIDATES = [
    os.environ.get("POSTER_BROWSER", ""),
    shutil.which("chrome") or "",
    shutil.which("chromium") or "",
    shutil.which("google-chrome") or "",
    shutil.which("msedge") or "",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser() -> str | None:
    for candidate in BROWSER_CANDIDATES:
        if candidate and Path(candidate).is_file():
            return candidate
    return None


def render_with_playwright(
    html_path: Path, png_path: Path, pdf_path: Path, width: int, height: int
) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False

    uri = html_path.resolve().as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto(uri, wait_until="networkidle")
        page.screenshot(path=str(png_path), full_page=False)
        page.pdf(path=str(pdf_path), prefer_css_page_size=True, print_background=True)
        browser.close()
    return True


def render_with_cli_browser(
    browser_exe: str, html_path: Path, png_path: Path, pdf_path: Path | None, width: int, height: int
) -> None:
    uri = html_path.resolve().as_uri()
    with tempfile.TemporaryDirectory(prefix="poster_browser_") as profile_dir:
        common = [
            browser_exe,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            f"--user-data-dir={profile_dir}",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            "--virtual-time-budget=3000",
        ]
        subprocess.run(
            [*common, f"--screenshot={png_path}", uri],
            check=True,
            timeout=30,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if not png_path.is_file():
            raise RuntimeError(
                f"Browser '{browser_exe}' exited without creating {png_path.name}. "
                "Install Playwright or run outside a restricted sandbox."
            )
        if pdf_path is not None:
            subprocess.run(
                [*common, "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", uri],
                check=True,
                timeout=30,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )


def build_squint_qa_html(poster_png: Path, width: int, height: int) -> str:
    """Create a 3-distance visual audit sheet (10% squint, 30% scan, 50% inspect)."""
    uri = poster_png.resolve().as_uri()
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1600px;
    height: 920px;
    background: #141414;
    color: #e6e2d8;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    padding: 36px;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}
  header {{
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    border-bottom: 1px solid #333;
    padding-bottom: 12px;
  }}
  .grid {{
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 32px;
    flex: 1;
  }}
  .panel {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }}
  .label {{
    font-size: 11px;
    letter-spacing: 0.12em;
    color: #9c988e;
    text-transform: uppercase;
  }}
  img {{
    display: block;
    border: 1px solid #2d2d2d;
    background: #000;
  }}
</style>
</head>
<body>
  <header>
    <span>LITHO — 3-DISTANCE VISUAL QA</span>
    <span>SOURCE: {width}x{height}PX</span>
  </header>
  <div class="grid">
    <div class="panel">
      <img src="{uri}" style="height: 160px; width: auto;" />
      <span class="label">10% SQUINT (10 FT SILHOUETTE)</span>
    </div>
    <div class="panel">
      <img src="{uri}" style="height: 380px; width: auto;" />
      <span class="label">30% SCAN (3 FT HIERARCHY)</span>
    </div>
    <div class="panel">
      <img src="{uri}" style="height: 760px; width: auto;" />
      <span class="label">GALLERY CHECK (EDGE / TANGENT / CONTRAST)</span>
    </div>
  </div>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Render HTML poster to PNG, PDF, and 3-distance squint QA.")
    parser.add_argument("html", type=Path, help="Path to poster HTML file")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (defaults to HTML parent)")
    parser.add_argument("--width", type=int, default=1800, help="Canvas width in pixels (default: 1800)")
    parser.add_argument("--height", type=int, default=2400, help="Canvas height in pixels (default: 2400)")
    args = parser.parse_args()

    html_path = args.html.resolve()
    if not html_path.is_file():
        print(f"ERROR: HTML file not found: {html_path}", file=sys.stderr)
        return 1

    out_dir = (args.out_dir or html_path.parent).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = html_path.stem
    png_path = out_dir / f"{stem}.png"
    pdf_path = out_dir / f"{stem}.pdf"
    qa_png_path = out_dir / f"{stem}-squint-qa.png"

    browser_exe = find_browser()
    used_playwright = render_with_playwright(html_path, png_path, pdf_path, args.width, args.height)

    if not used_playwright:
        if not browser_exe:
            print(
                "ERROR: Neither Playwright nor a Chromium/Edge/Chrome binary was found. "
                "Set POSTER_BROWSER=/path/to/chrome or install Playwright.",
                file=sys.stderr,
            )
            return 2
        try:
            render_with_cli_browser(browser_exe, html_path, png_path, pdf_path, args.width, args.height)
        except (subprocess.SubprocessError, RuntimeError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 3

    # Render 3-distance squint QA sheet
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(build_squint_qa_html(png_path, args.width, args.height))
        tmp_path = Path(tmp.name)

    try:
        if used_playwright:
            from playwright.sync_api import sync_playwright

            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page(viewport={"width": 1600, "height": 920})
                page.goto(tmp_path.resolve().as_uri(), wait_until="networkidle")
                page.screenshot(path=str(qa_png_path), full_page=False)
                browser.close()
        elif browser_exe:
            render_with_cli_browser(browser_exe, tmp_path, qa_png_path, None, 1600, 920)
    finally:
        tmp_path.unlink(missing_ok=True)

    print(f"Rendered PNG: {png_path}")
    print(f"Rendered PDF: {pdf_path}")
    print(f"Rendered QA:  {qa_png_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
