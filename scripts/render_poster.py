#!/usr/bin/env python3
"""Render an HTML/SVG poster into full-size and thumbnail PNG previews for Visual QA.

Zero third-party dependencies. Uses headless Chrome/Chromium/Edge to render the
HTML (waiting for Google Fonts and JS layout via virtual time budget), then
generates a phone-scale thumbnail for the Thumbnail Test.

Usage:
    python3 render_poster.py /path/to/index.html
    python3 render_poster.py /path/to/index.html --width 800 --height 1200 --scale 2
"""

from __future__ import annotations

import argparse
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path


CHROME_CANDIDATES = [
    os.environ.get("CHROME_BIN", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    shutil.which("google-chrome") or "",
    shutil.which("google-chrome-stable") or "",
    shutil.which("chromium") or "",
    shutil.which("chromium-browser") or "",
]


def find_browser() -> str | None:
    for candidate in CHROME_CANDIDATES:
        if candidate and Path(candidate).is_file():
            return candidate
    return None


def png_dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return (0, 0)
    return struct.unpack(">II", header[16:24])


def capture_png(
    browser: str,
    file_uri: str,
    out_path: Path,
    width: int,
    height: int,
    scale: float,
    wait_ms: int,
) -> None:
    with tempfile.TemporaryDirectory(prefix="poster_chrome_") as profile_dir:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--hide-scrollbars",
            "--run-all-compositor-stages-before-draw",
            f"--virtual-time-budget={wait_ms}",
            f"--force-device-scale-factor={scale}",
            f"--window-size={width},{height}",
            f"--screenshot={out_path}",
            file_uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not out_path.is_file():
            raise RuntimeError(
                f"Headless capture failed (code {res.returncode}):\n{res.stderr.strip()}"
            )


def make_thumbnail(
    browser: str,
    file_uri: str,
    full_path: Path,
    thumb_path: Path,
    width: int,
    height: int,
    thumb_width: int,
    wait_ms: int,
) -> None:
    # 1. Fast native macOS sips
    sips = shutil.which("sips")
    if sips:
        res = subprocess.run(
            [sips, "--resampleWidth", str(thumb_width), str(full_path), "--out", str(thumb_path)],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0 and thumb_path.is_file():
            return

    # 2. Optional Pillow resize
    try:
        from PIL import Image  # type: ignore

        with Image.open(full_path) as img:
            ratio = thumb_width / img.width
            img.resize((thumb_width, max(1, round(img.height * ratio))), Image.LANCZOS).save(thumb_path)
            return
    except Exception:
        pass

    # 3. Cross-platform headless Chrome fallback
    thumb_height = max(1, round(height * (thumb_width / width)))
    capture_png(browser, file_uri, thumb_path, thumb_width, thumb_height, 1, wait_ms)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render HTML/SVG poster into full-size and thumbnail PNG previews."
    )
    parser.add_argument("html", help="Path to the poster HTML file")
    parser.add_argument("--out-dir", help="Output directory (defaults to HTML parent directory)")
    parser.add_argument("--width", type=int, default=800, help="Viewport width in CSS px (default: 800)")
    parser.add_argument("--height", type=int, default=1200, help="Viewport height in CSS px (default: 1200)")
    parser.add_argument("--scale", type=float, default=2.0, help="Device scale factor for full PNG (default: 2.0)")
    parser.add_argument("--thumb-width", type=int, default=260, help="Thumbnail width in px (default: 260)")
    parser.add_argument("--wait-ms", type=int, default=4000, help="Virtual time budget for fonts/JS in ms (default: 4000)")
    parser.add_argument("--prefix", default="preview", help="Output filename prefix (default: preview)")
    args = parser.parse_args()

    html_path = Path(args.html).expanduser().resolve()
    if not html_path.is_file():
        print(f"Error: HTML file not found: {html_path}", file=sys.stderr)
        return 1

    browser = find_browser()
    if not browser:
        print(
            "Error: No Chrome/Chromium/Edge binary found. Set CHROME_BIN or install Chrome.",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else html_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    full_path = out_dir / f"{args.prefix}_full.png"
    thumb_path = out_dir / f"{args.prefix}_thumb.png"
    file_uri = html_path.as_uri()

    capture_png(browser, file_uri, full_path, args.width, args.height, args.scale, args.wait_ms)
    make_thumbnail(
        browser, file_uri, full_path, thumb_path, args.width, args.height, args.thumb_width, args.wait_ms
    )

    fw, fh = png_dimensions(full_path)
    tw, th = png_dimensions(thumb_path)
    print(f"Full:  {full_path} ({fw}x{fh})")
    print(f"Thumb: {thumb_path} ({tw}x{th})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
