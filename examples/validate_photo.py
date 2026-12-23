#!/usr/bin/env python3
"""Validate a menu photo's width, height, and format separately against the dataset.

Uses only the Python standard library and reads the published JSON specs without
modifying any platform data.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "delivery-photo-specs-2027.json"

FORMAT_ALIASES: dict[str, str] = {
    "JPEG": "JPG",
}

_DIM_PAIR_RE = re.compile(r"^\s*(\d+)\s*[×xX]\s*(\d+)\s*(?:px)?\s*$")
_WIDTH_ONLY_RE = re.compile(r"^\s*(\d+)\s*px\s+wide\s*$", re.IGNORECASE)


def load_dataset(path: Path = DATASET_PATH) -> dict[str, Any]:
    """Load the delivery photo specification dataset from JSON."""
    with path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or not isinstance(data.get("platforms"), list):
        raise TypeError(f"Invalid dataset structure in {path}")
    return data


def parse_min_dimensions(min_px: str) -> tuple[int, int | None]:
    """Parse a platform `minPx` string into `(min_width, min_height | None)`.

    Supports `"W × H px"` (Unicode × or ASCII x) and width-only values such as
    Instagram's `"1080 px wide"`.
    """
    pair_match = _DIM_PAIR_RE.match(min_px)
    if pair_match:
        return int(pair_match.group(1)), int(pair_match.group(2))

    width_only_match = _WIDTH_ONLY_RE.match(min_px)
    if width_only_match:
        return int(width_only_match.group(1)), None

    raise ValueError(f"Unrecognized minPx format: {min_px!r}")


def parse_recommended_dimensions(recommended: str) -> list[tuple[int, int]]:
    """Parse a platform `recommended` string into a list of `(width, height)` pairs."""
    parts = [part.strip() for part in recommended.split(",") if part.strip()]
    if not parts:
        raise ValueError(f"Empty recommended dimensions: {recommended!r}")

    dims: list[tuple[int, int]] = []
    for part in parts:
        match = _DIM_PAIR_RE.match(part)
        if not match:
            raise ValueError(f"Unrecognized recommended dimension: {part!r}")
        dims.append((int(match.group(1)), int(match.group(2))))
    return dims


def normalize_format(file_format: str) -> str:
    """Normalize an image format or file extension to uppercase canonical form."""
    if not isinstance(file_format, str):
        raise TypeError("file_format must be a string")
    cleaned = file_format.strip().lstrip(".").upper()
    if not cleaned:
        raise ValueError("file_format must not be empty")
    return FORMAT_ALIASES.get(cleaned, cleaned)


def parse_formats(format_field: str) -> tuple[str, ...]:
    """Parse a comma-separated platform `format` field into normalized tokens."""
    tokens = [normalize_format(token) for token in format_field.split(",") if token.strip()]
    if not tokens:
        raise ValueError(f"Empty format field: {format_field!r}")
    return tuple(tokens)


def _require_positive_int(name: str, value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return value


def validate_photo(
    platform: dict[str, Any],
    width: int,
    height: int,
    file_format: str,
) -> dict[str, Any]:
    """Validate width, height, and format independently for a single platform entry.

    Returns a structured result where each dimension and the format have their own
    pass/fail status (`checks.width`, `checks.height`, `checks.format`) so callers
    always see every failure instead of stopping at the first error.
    """
    actual_width = _require_positive_int("width", width)
    actual_height = _require_positive_int("height", height)
    actual_format = normalize_format(file_format)

    min_width, min_height = parse_min_dimensions(platform["minPx"])
    allowed_formats = parse_formats(platform["format"])
    recommended_dims = parse_recommended_dimensions(platform["recommended"])

    width_ok = actual_width >= min_width
    width_message = (
        f"width {actual_width} px meets minimum {min_width} px."
        if width_ok
        else f"width {actual_width} px is below minimum {min_width} px."
    )

    if min_height is None:
        height_ok = True
        height_message = (
            f"no minimum height specified ({actual_height} px provided; "
            f'dataset minimum is "{platform["minPx"]}").'
        )
    else:
        height_ok = actual_height >= min_height
        height_message = (
            f"height {actual_height} px meets minimum {min_height} px."
            if height_ok
            else f"height {actual_height} px is below minimum {min_height} px."
        )

    format_ok = actual_format in allowed_formats
    allowed_label = ", ".join(allowed_formats)
    format_message = (
        f"format {actual_format} is allowed ({allowed_label})."
        if format_ok
        else f"format {actual_format} is not allowed (expected {allowed_label})."
    )

    return {
        "platform": platform["id"],
        "name": platform["name"],
        "ok": width_ok and height_ok and format_ok,
        "checks": {
            "width": {
                "ok": width_ok,
                "actual": actual_width,
                "min": min_width,
                "message": width_message,
            },
            "height": {
                "ok": height_ok,
                "actual": actual_height,
                "min": min_height,
                "message": height_message,
            },
            "format": {
                "ok": format_ok,
                "actual": actual_format,
                "allowed": list(allowed_formats),
                "message": format_message,
            },
        },
        "recommended": [{"width": w, "height": h} for w, h in recommended_dims],
        "aiAllowed": bool(platform["aiAllowed"]),
    }


def validate_photo_for_platform(
    platform_id: str,
    width: int,
    height: int,
    file_format: str,
    dataset_path: Path = DATASET_PATH,
) -> dict[str, Any]:
    """Look up a platform by ID (case-insensitive) and validate photo inputs."""
    dataset = load_dataset(dataset_path)
    target = platform_id.strip().lower()
    for platform in dataset["platforms"]:
        if str(platform["id"]).lower() == target:
            return validate_photo(platform, width, height, file_format)

    available = ", ".join(str(platform["id"]) for platform in dataset["platforms"])
    raise KeyError(f"Unknown platform {platform_id!r}. Available IDs: {available}")


def format_result_text(result: dict[str, Any]) -> str:
    """Format a single validation result with explicit width, height, and format lines."""
    status = "PASS" if result["ok"] else "FAIL"
    checks = result["checks"]
    lines = [
        f'{result["name"]} ({result["platform"]}): {status}',
        f'  width:  {"PASS" if checks["width"]["ok"] else "FAIL"} - {checks["width"]["message"]}',
        f'  height: {"PASS" if checks["height"]["ok"] else "FAIL"} - {checks["height"]["message"]}',
        f'  format: {"PASS" if checks["format"]["ok"] else "FAIL"} - {checks["format"]["message"]}',
    ]
    return "\n".join(lines)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Validate photo width, height, and format separately against the "
            "2027 delivery app photo specs dataset."
        )
    )
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument(
        "--platform",
        help="Platform ID from the dataset (for example: doordash, ubereats, ifood, instagram).",
    )
    target.add_argument(
        "--all",
        action="store_true",
        help="Validate against all platforms in the dataset.",
    )
    parser.add_argument("--width", type=int, required=True, help="Image width in pixels.")
    parser.add_argument("--height", type=int, required=True, help="Image height in pixels.")
    parser.add_argument(
        "--format",
        dest="file_format",
        required=True,
        help="Image format or extension (for example: jpg, jpeg, png, webp, heic).",
    )
    parser.add_argument(
        "--dataset",
        type=Path,
        default=DATASET_PATH,
        help="Path to delivery-photo-specs-2027.json (defaults to repo dataset).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.all:
            dataset = load_dataset(args.dataset)
            results = [
                validate_photo(platform, args.width, args.height, args.file_format)
                for platform in dataset["platforms"]
            ]
        else:
            results = [
                validate_photo_for_platform(
                    args.platform,
                    args.width,
                    args.height,
                    args.file_format,
                    dataset_path=args.dataset,
                )
            ]
    except (KeyError, TypeError, ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        payload: Any = results if args.all else results[0]
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print("\n\n".join(format_result_text(item) for item in results))

    return 0 if all(item["ok"] for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
