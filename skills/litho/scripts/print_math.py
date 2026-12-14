#!/usr/bin/env python3
"""Deterministic color contrast, CMYK ink-limit, gamut-risk, and image geometry helper.

Zero third-party dependencies (Python 3 stdlib only). Eliminates LLM-guessed
WCAG contrast ratios, CMYK total-ink-coverage estimates, and print crop math.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import struct
import sys
from pathlib import Path


def parse_hex(value: str) -> tuple[int, int, int]:
    cleaned = value.strip().lstrip("#")
    if len(cleaned) == 3:
        cleaned = "".join(c * 2 for c in cleaned)
    if len(cleaned) != 6:
        raise ValueError(f"Invalid hex color: {value!r}")
    return int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg_hex: str, bg_hex: str) -> dict[str, object]:
    fg = parse_hex(fg_hex)
    bg = parse_hex(bg_hex)
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    bright, dark = max(l1, l2), min(l1, l2)
    ratio = round((bright + 0.05) / (dark + 0.05), 2)
    return {
        "fg": f"#{fg[0]:02x}{fg[1]:02x}{fg[2]:02x}",
        "bg": f"#{bg[0]:02x}{bg[1]:02x}{bg[2]:02x}",
        "ratio": ratio,
        "display_pass_4_5": ratio >= 4.5,
        "micro_meta_pass_7_0": ratio >= 7.0,
    }


def check_tac(c: float, m: float, y: float, k: float, stock: str = "uncoated") -> dict[str, object]:
    for name, val in (("C", c), ("M", m), ("Y", y), ("K", k)):
        if not 0.0 <= val <= 100.0:
            raise ValueError(f"Channel {name}={val} out of 0..100 range")
    tac = round(c + m + y + k, 1)
    limit = 260.0 if stock == "uncoated" else 300.0
    is_pure_100k = c == 0 and m == 0 and y == 0 and k == 100
    return {
        "cmyk": [c, m, y, k],
        "tac_percent": tac,
        "stock": stock,
        "limit_percent": limit,
        "tac_pass": tac <= limit,
        "safe_for_small_type_10pt": is_pure_100k,
    }


def check_gamut_risk(hex_color: str) -> dict[str, object]:
    r, g, b = parse_hex(hex_color)
    h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
    deg = round(h * 360.0, 1)
    # Out-of-gamut CMYK danger zones: vivid electric cyan/blue, neon green, neon violet/magenta
    in_danger_hue = (165 <= deg <= 285) or (295 <= deg <= 335) or (85 <= deg <= 155)
    high_risk = s >= 0.78 and v >= 0.72 and in_danger_hue
    moderate_risk = s >= 0.85 and v >= 0.80
    risk = "high" if high_risk else ("moderate" if moderate_risk else "low")
    note = (
        "Exceeds standard FOGRA39/GRACoL CMYK gamut; clamp saturation or specify a Spot Pantone ink."
        if risk in {"high", "moderate"}
        else "Safely reproducible within standard 4-color CMYK."
    )
    return {
        "hex": f"#{r:02x}{g:02x}{b:02x}",
        "hsv": [deg, round(s * 100, 1), round(v * 100, 1)],
        "cmyk_shift_risk": risk,
        "note": note,
    }


def read_image_dimensions(path: Path) -> tuple[int, int, str]:
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return w, h, "PNG"
    if data[:2] == b"\xff\xd8":
        idx = 2
        while idx + 4 < len(data):
            if data[idx] != 0xFF:
                idx += 1
                continue
            marker = data[idx + 1]
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                idx += 2
                continue
            if idx + 4 > len(data):
                break
            seg_len = struct.unpack(">H", data[idx + 2 : idx + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[idx + 5 : idx + 9])
                return w, h, "JPEG"
            idx += 2 + seg_len
    raise ValueError(f"Unsupported or unreadable PNG/JPEG header: {path}")


def inspect_image(path: Path) -> dict[str, object]:
    w, h, fmt = read_image_dimensions(path)
    gcd = math.gcd(w, h)
    ratio = round(w / h, 4)
    targets = {
        "2:3 (24x36)": 2 / 3,
        "3:4 (18x24)": 3 / 4,
        "4:5 (16x20)": 4 / 5,
        "B1 (1:1.414)": 1 / math.sqrt(2),
        "1:1 (LP)": 1.0,
    }
    closest = min(targets.items(), key=lambda item: abs(item[1] - ratio))[0]
    return {
        "format": fmt,
        "width_px": w,
        "height_px": h,
        "reduced_ratio": f"{w // gcd}:{h // gcd}",
        "decimal_ratio": ratio,
        "max_300dpi_inches": [round(w / 300.0, 2), round(h / 300.0, 2)],
        "max_300dpi_mm": [round(w / 300.0 * 25.4, 1), round(h / 300.0 * 25.4, 1)],
        "closest_print_ratio": closest,
    }


def check_scale(poster_h_px: float, display_pct: float, meta_pct: float, dpi: float = 300.0) -> dict[str, object]:
    if meta_pct <= 0 or display_pct <= 0 or poster_h_px <= 0:
        raise ValueError("All scale inputs must be positive")
    ratio = round(display_pct / meta_pct, 2)
    disp_px = round(poster_h_px * (display_pct / 100.0), 1)
    meta_px = round(poster_h_px * (meta_pct / 100.0), 1)
    return {
        "display_to_meta_ratio": ratio,
        "tdc_scale_pass_8_to_1": ratio >= 8.0,
        "display_px": disp_px,
        "meta_px": meta_px,
        "display_pt_at_dpi": round(disp_px * 72.0 / dpi, 1),
        "meta_pt_at_dpi": round(meta_px * 72.0 / dpi, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Print, contrast, gamut, and scale math calculator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_c = sub.add_parser("contrast", help="Compute WCAG contrast ratio for two hex colors")
    p_c.add_argument("fg")
    p_c.add_argument("bg")

    p_t = sub.add_parser("tac", help="Compute CMYK Total Area Coverage (TAC %)")
    p_t.add_argument("c", type=float)
    p_t.add_argument("m", type=float)
    p_t.add_argument("y", type=float)
    p_t.add_argument("k", type=float)
    p_t.add_argument("--stock", choices=("uncoated", "coated"), default="uncoated")

    p_g = sub.add_parser("gamut", help="Estimate CMYK print-gamut shift risk for an sRGB hex color")
    p_g.add_argument("hex")

    p_i = sub.add_parser("image", help="Inspect PNG/JPEG pixel size and 300 DPI print geometry")
    p_i.add_argument("path", type=Path)

    p_s = sub.add_parser("scale", help="Verify >=8:1 display-to-metadata scale ratio")
    p_s.add_argument("poster_height_px", type=float)
    p_s.add_argument("display_pct", type=float)
    p_s.add_argument("meta_pct", type=float)
    p_s.add_argument("--dpi", type=float, default=300.0)

    args = parser.parse_args()
    try:
        if args.cmd == "contrast":
            out = contrast_ratio(args.fg, args.bg)
        elif args.cmd == "tac":
            out = check_tac(args.c, args.m, args.y, args.k, args.stock)
        elif args.cmd == "gamut":
            out = check_gamut_risk(args.hex)
        elif args.cmd == "image":
            out = inspect_image(args.path)
        else:
            out = check_scale(args.poster_height_px, args.display_pct, args.meta_pct, args.dpi)
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
