"""Read-only PNG alpha/resolution checks with optional diagnostic composites.

--width-mm is the width at which the whole PNG canvas is placed. Effective ppi is
native canvas pixels / placed inches. When the canvas has transparent padding, the
visible object is smaller on the page but keeps the same ppi; the report also gives
the object's placed width so that padding is not mistaken for a larger illustration.
Use --object-width-mm instead when you know the width the visible object should occupy
(for example, when the node will be cropped with trim/clip): ppi is then computed from
the visible bounding box.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw


def positive(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Value must be positive and finite")
    return number


def inspect(path: Path, width_mm: float | None, min_ppi: float, require_alpha: bool,
            object_width_mm: float | None = None) -> tuple[dict, Image.Image]:
    with Image.open(path) as source:
        if source.format != "PNG":
            raise ValueError("Expected a PNG file, checked by decoded format")
        native_mode = source.mode
        stored_alpha = "A" in source.getbands() or "transparency" in source.info
        rgba = source.convert("RGBA")
    alpha = rgba.getchannel("A")
    lo, hi = alpha.getextrema()
    bounds = alpha.getbbox()
    visible_w = (bounds[2] - bounds[0]) if bounds else 0
    if object_width_mm:
        if not visible_w:
            raise ValueError("No visible pixels; --object-width-mm cannot be applied")
        ppi = visible_w / (object_width_mm / 25.4)
        width_mm = object_width_mm * rgba.width / visible_w
    else:
        ppi = rgba.width / (width_mm / 25.4)
    padding = 1 - visible_w / rgba.width if rgba.width else 0
    failures = []
    if hi == 0:
        failures.append("Image is fully transparent")
    if require_alpha and (not stored_alpha or lo == 255):
        failures.append("No effective transparency; alpha is absent or fully opaque")
    if ppi < min_ppi:
        failures.append(f"Native effective ppi {ppi:.1f} is below {min_ppi:.1f}")
    warnings = []
    if padding > 0.25:
        warnings.append(f"{padding:.0%} of the canvas width is transparent padding; "
                        "trim it or account for it when sizing the node and its anchors")
    histogram = alpha.histogram()
    result = {
        "file": str(path.resolve()), "mode": native_mode, "pixel_size": list(rgba.size),
        "stored_transparency": stored_alpha, "alpha_extrema": [lo, hi],
        "transparent_pixel_fraction": histogram[0] / (rgba.width * rgba.height),
        "partially_transparent_pixel_fraction": sum(histogram[1:255]) / (rgba.width * rgba.height),
        "visible_bbox": list(bounds) if bounds else None,
        "placed_canvas_width_mm": round(width_mm, 2), "effective_ppi": round(ppi, 2),
        "visible_object_width_mm": round(width_mm * visible_w / rgba.width, 2) if rgba.width else None,
        "horizontal_padding_fraction": round(padding, 3),
        "ppi_basis": "visible object" if object_width_mm else "whole canvas",
        "minimum_ppi": min_ppi, "failures": failures,
        "warnings": warnings, "mechanical_result": "FAIL" if failures else "PASS",
        "manual_review_required": "Inspect halos, fake checkerboards, clipping, object identity, and intended background",
    }
    return result, rgba


def diagnostic(rgba: Image.Image, output: Path) -> None:
    thumb = rgba.copy()
    thumb.thumbnail((550, 450))
    panel_w, panel_h = 580, 500
    sheet = Image.new("RGB", (panel_w * 3, panel_h), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (label, color) in enumerate([("White", "#ffffff"), ("Gray", "#d7dce2"), ("Dark", "#173148")]):
        panel = Image.new("RGBA", (panel_w, panel_h - 30), color)
        panel.alpha_composite(thumb, ((panel_w - thumb.width) // 2, (panel.height - thumb.height) // 2))
        sheet.paste(panel.convert("RGB"), (i * panel_w, 30))
        draw.text((i * panel_w + 12, 8), label + " background / inspection only", fill="black")
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    size = parser.add_mutually_exclusive_group(required=True)
    size.add_argument("--width-mm", type=positive, help="placed width of the whole PNG canvas")
    size.add_argument("--object-width-mm", type=positive, help="placed width of the visible object")
    parser.add_argument("--min-ppi", type=positive, default=350,
                        help="default 350: a margin above IEEE's 'greater than 300 dpi' for colour/grayscale; "
                             "set the actual venue threshold when known")
    parser.add_argument("--require-alpha", action="store_true")
    parser.add_argument("--preview", type=Path)
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    for destination in (args.preview, args.json_path):
        if destination and destination.resolve() == args.image.resolve():
            parser.error("Diagnostic output must not overwrite the input image")
    if args.preview and args.json_path and args.preview.resolve() == args.json_path.resolve():
        parser.error("Preview and JSON outputs must be different files")
    result, rgba = inspect(args.image, args.width_mm, args.min_ppi, args.require_alpha, args.object_width_mm)
    if args.preview:
        diagnostic(rgba, args.preview)
    encoded = json.dumps(result, indent=2)
    if args.json_path:
        args.json_path.parent.mkdir(parents=True, exist_ok=True)
        args.json_path.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    raise SystemExit(1 if result["failures"] else 0)


if __name__ == "__main__":
    main()
