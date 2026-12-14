#!/usr/bin/env python3
"""Unit tests for litho deterministic helpers and package integrity."""

from __future__ import annotations

import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import print_math  # noqa: E402


def make_minimal_png(width: int, height: int) -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    def chunk(tag: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IEND", b"")


def make_minimal_jpeg(width: int, height: int) -> bytes:
    sof0 = struct.pack(">BHHB", 8, height, width, 3) + b"\x01\x11\x00\x02\x11\x01\x03\x11\x01"
    sof0_seg = b"\xff\xc0" + struct.pack(">H", len(sof0) + 2) + sof0
    return b"\xff\xd8" + sof0_seg + b"\xff\xd9"


class PrintMathTests(unittest.TestCase):
    def test_contrast_black_white_and_low_contrast(self) -> None:
        bw = print_math.contrast_ratio("#FFFFFF", "#000000")
        self.assertEqual(bw["ratio"], 21.0)
        self.assertTrue(bw["display_pass_4_5"])
        self.assertTrue(bw["micro_meta_pass_7_0"])

        low = print_math.contrast_ratio("#777777", "#555555")
        self.assertFalse(low["display_pass_4_5"])
        self.assertFalse(low["micro_meta_pass_7_0"])

    def test_tac_uncoated_and_pure_100k(self) -> None:
        rich = print_math.check_tac(40, 30, 30, 100, stock="uncoated")
        self.assertEqual(rich["tac_percent"], 200.0)
        self.assertTrue(rich["tac_pass"])
        self.assertFalse(rich["safe_for_small_type_10pt"])

        over = print_math.check_tac(80, 70, 70, 100, stock="uncoated")
        self.assertFalse(over["tac_pass"])

        pure_k = print_math.check_tac(0, 0, 0, 100, stock="uncoated")
        self.assertTrue(pure_k["safe_for_small_type_10pt"])

    def test_gamut_risk(self) -> None:
        neon = print_math.check_gamut_risk("#00FFFF")
        self.assertEqual(neon["cmyk_shift_risk"], "high")
        earth = print_math.check_gamut_risk("#C83E2B")
        self.assertEqual(earth["cmyk_shift_risk"], "low")

    def test_scale_ratio_gate(self) -> None:
        ok = print_math.check_scale(7200, 11.5, 1.0, dpi=300)
        self.assertEqual(ok["display_to_meta_ratio"], 11.5)
        self.assertTrue(ok["tdc_scale_pass_8_to_1"])

        fail = print_math.check_scale(7200, 5.0, 1.0, dpi=300)
        self.assertFalse(fail["tdc_scale_pass_8_to_1"])

    def test_png_and_jpeg_header_inspection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            png_path = Path(tmp) / "sample.png"
            jpg_path = Path(tmp) / "sample.jpg"
            png_path.write_bytes(make_minimal_png(5400, 7200))
            jpg_path.write_bytes(make_minimal_jpeg(2400, 3600))

            png_info = print_math.inspect_image(png_path)
            self.assertEqual(png_info["reduced_ratio"], "3:4")
            self.assertEqual(png_info["max_300dpi_inches"], [18.0, 24.0])
            self.assertEqual(png_info["closest_print_ratio"], "3:4 (18x24)")

            jpg_info = print_math.inspect_image(jpg_path)
            self.assertEqual(jpg_info["reduced_ratio"], "2:3")
            self.assertEqual(jpg_info["closest_print_ratio"], "2:3 (24x36)")

    def test_validate_skill_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "validate_skill.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        self.assertIn("PASS: litho", proc.stdout)


if __name__ == "__main__":
    unittest.main()
