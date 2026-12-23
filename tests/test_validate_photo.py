#!/usr/bin/env python3
"""Executable regression tests for examples/validate_photo.py and dataset parity."""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "examples" / "validate_photo.py"
JSON_PATH = ROOT / "data" / "delivery-photo-specs-2027.json"
CSV_PATH = ROOT / "data" / "delivery-photo-specs-2027.csv"

sys.path.insert(0, str(ROOT / "examples"))
import validate_photo as vp


class TestDatasetParsingAndParity(unittest.TestCase):
    def test_all_published_platforms_parse_cleanly(self) -> None:
        dataset = vp.load_dataset(JSON_PATH)
        platforms = dataset["platforms"]
        self.assertEqual(dataset["count"], len(platforms))
        self.assertEqual(len(platforms), 24)

        for platform in platforms:
            min_w, min_h = vp.parse_min_dimensions(platform["minPx"])
            self.assertGreater(min_w, 0, platform["id"])
            if min_h is not None:
                self.assertGreater(min_h, 0, platform["id"])

            recommended = vp.parse_recommended_dimensions(platform["recommended"])
            self.assertTrue(recommended, platform["id"])
            for w, h in recommended:
                self.assertGreater(w, 0, platform["id"])
                self.assertGreater(h, 0, platform["id"])

            formats = vp.parse_formats(platform["format"])
            self.assertTrue(formats, platform["id"])

    def test_json_and_csv_stay_in_parity(self) -> None:
        dataset = vp.load_dataset(JSON_PATH)
        with CSV_PATH.open(encoding="utf-8", newline="") as fh:
            csv_rows = list(csv.DictReader(fh))

        self.assertEqual(len(dataset["platforms"]), len(csv_rows))
        for platform, row in zip(dataset["platforms"], csv_rows, strict=True):
            for key in (
                "id",
                "name",
                "ratio",
                "recommended",
                "minPx",
                "format",
                "maxSize",
                "aiPolicy",
                "foodPhotoKit",
                "specUrl",
            ):
                self.assertEqual(str(platform[key]), row[key], f"{platform['id']}.{key}")
            self.assertEqual("; ".join(platform["regions"]), row["regions"], platform["id"])
            self.assertEqual(str(platform["aiAllowed"]).lower(), row["aiAllowed"], platform["id"])

    def test_instagram_width_only_and_multi_recommended_parse(self) -> None:
        self.assertEqual(vp.parse_min_dimensions("1080 px wide"), (1080, None))
        self.assertEqual(
            vp.parse_recommended_dimensions("1080×1080, 1080×1350, 1080×1920"),
            [(1080, 1080), (1080, 1350), (1080, 1920)],
        )

    def test_parse_errors_on_malformed_specs(self) -> None:
        with self.assertRaises(ValueError):
            vp.parse_min_dimensions("invalid")
        with self.assertRaises(ValueError):
            vp.parse_recommended_dimensions("")
        with self.assertRaises(ValueError):
            vp.parse_recommended_dimensions("1080 wide")
        with self.assertRaises(ValueError):
            vp.parse_formats(" , ")


class TestSeparateValidation(unittest.TestCase):
    def test_width_pass_height_fail_format_pass_on_asymmetric_ifood(self) -> None:
        result = vp.validate_photo_for_platform("ifood", 320, 250, "jpg")
        self.assertFalse(result["ok"])
        self.assertTrue(result["checks"]["width"]["ok"])
        self.assertFalse(result["checks"]["height"]["ok"])
        self.assertTrue(result["checks"]["format"]["ok"])
        self.assertEqual(result["checks"]["width"]["min"], 300)
        self.assertEqual(result["checks"]["height"]["min"], 275)

    def test_width_fail_height_pass_format_pass_on_doordash(self) -> None:
        result = vp.validate_photo_for_platform("doordash", 1200, 900, "png")
        self.assertFalse(result["ok"])
        self.assertFalse(result["checks"]["width"]["ok"])
        self.assertTrue(result["checks"]["height"]["ok"])
        self.assertTrue(result["checks"]["format"]["ok"])
        self.assertEqual(result["checks"]["width"]["min"], 1400)
        self.assertEqual(result["checks"]["height"]["min"], 800)

    def test_width_pass_height_pass_format_fail_and_platform_specific_formats(self) -> None:
        doordash_webp = vp.validate_photo_for_platform("doordash", 1400, 800, "webp")
        self.assertFalse(doordash_webp["ok"])
        self.assertTrue(doordash_webp["checks"]["width"]["ok"])
        self.assertTrue(doordash_webp["checks"]["height"]["ok"])
        self.assertFalse(doordash_webp["checks"]["format"]["ok"])

        ubereats_webp = vp.validate_photo_for_platform("ubereats", 1200, 800, "webp")
        self.assertTrue(ubereats_webp["ok"])
        self.assertTrue(ubereats_webp["checks"]["format"]["ok"])

        ifood_heic = vp.validate_photo_for_platform("ifood", 1200, 1200, ".heic")
        self.assertTrue(ifood_heic["ok"])
        self.assertEqual(ifood_heic["checks"]["format"]["actual"], "HEIC")

        rappi_heic = vp.validate_photo_for_platform("rappi", 1080, 1080, "heic")
        self.assertFalse(rappi_heic["ok"])
        self.assertFalse(rappi_heic["checks"]["format"]["ok"])

    def test_all_three_failures_reported_without_short_circuiting(self) -> None:
        result = vp.validate_photo_for_platform("ifood", 200, 200, "gif")
        self.assertFalse(result["ok"])
        self.assertFalse(result["checks"]["width"]["ok"])
        self.assertFalse(result["checks"]["height"]["ok"])
        self.assertFalse(result["checks"]["format"]["ok"])

    def test_instagram_handles_width_only_min_and_jpeg_alias(self) -> None:
        passing = vp.validate_photo_for_platform("instagram", 1080, 1350, ".jpeg")
        self.assertTrue(passing["ok"])
        self.assertTrue(passing["checks"]["width"]["ok"])
        self.assertTrue(passing["checks"]["height"]["ok"])
        self.assertIsNone(passing["checks"]["height"]["min"])
        self.assertTrue(passing["checks"]["format"]["ok"])
        self.assertEqual(passing["checks"]["format"]["actual"], "JPG")
        self.assertEqual(
            passing["recommended"],
            [
                {"width": 1080, "height": 1080},
                {"width": 1080, "height": 1350},
                {"width": 1080, "height": 1920},
            ],
        )

        failing = vp.validate_photo_for_platform("instagram", 900, 1350, "gif")
        self.assertFalse(failing["ok"])
        self.assertFalse(failing["checks"]["width"]["ok"])
        self.assertTrue(failing["checks"]["height"]["ok"])
        self.assertFalse(failing["checks"]["format"]["ok"])

    def test_ai_allowed_metadata_preserved_for_restricted_platforms(self) -> None:
        result = vp.validate_photo_for_platform("deliveroo", 1200, 800, "jpg")
        self.assertTrue(result["ok"])
        self.assertFalse(result["aiAllowed"])

    def test_invalid_inputs_raise_explicit_errors(self) -> None:
        with self.assertRaises(ValueError):
            vp.validate_photo_for_platform("ubereats", 0, 800, "jpg")
        with self.assertRaises(ValueError):
            vp.validate_photo_for_platform("ubereats", 1200, -1, "jpg")
        with self.assertRaises(ValueError):
            vp.validate_photo_for_platform("ubereats", True, 800, "jpg")
        with self.assertRaises(ValueError):
            vp.validate_photo_for_platform("ubereats", 1200, 800, "  ")
        with self.assertRaises(KeyError):
            vp.validate_photo_for_platform("nonexistent", 1200, 800, "jpg")


class TestCLI(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_cli_json_reports_separate_checks_and_exit_code_1_on_failure(self) -> None:
        proc = self._run(
            "--platform",
            "ifood",
            "--width",
            "320",
            "--height",
            "250",
            "--format",
            "webp",
            "--json",
        )
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload["ok"])
        self.assertTrue(payload["checks"]["width"]["ok"])
        self.assertFalse(payload["checks"]["height"]["ok"])
        self.assertFalse(payload["checks"]["format"]["ok"])

    def test_cli_text_output_shows_width_height_format_lines_and_exit_0_on_pass(self) -> None:
        proc = self._run(
            "--platform",
            "ubereats",
            "--width",
            "1200",
            "--height",
            "800",
            "--format",
            "webp",
        )
        self.assertEqual(proc.returncode, 0)
        self.assertIn("width:  PASS", proc.stdout)
        self.assertIn("height: PASS", proc.stdout)
        self.assertIn("format: PASS", proc.stdout)

    def test_cli_all_platforms_returns_24_results(self) -> None:
        proc = self._run(
            "--all",
            "--width",
            "1400",
            "--height",
            "900",
            "--format",
            "jpg",
            "--json",
        )
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout)
        self.assertEqual(len(payload), 24)
        self.assertTrue(all(item["ok"] for item in payload))

    def test_cli_unknown_platform_exits_2(self) -> None:
        proc = self._run(
            "--platform",
            "unknown-app",
            "--width",
            "1200",
            "--height",
            "800",
            "--format",
            "jpg",
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("Unknown platform", proc.stderr)


if __name__ == "__main__":
    unittest.main()
