"""Mechanical QC for an exported one-page figure PDF at its intended placement size.

Reports page size, the scale applied by the manuscript placement, the smallest text at
final size, font embedding and Type 3 fonts, raster layers with effective ppi, outer
whitespace, and signs of outlined or raster-only text. Read-only; writes optional JSON.

Examples:
  python scripts/check_pdf_figure.py fig01.pdf --placement single
  python scripts/check_pdf_figure.py fig02.pdf --placement double --json fig02-check.json
  python scripts/check_pdf_figure.py fig03.pdf --width-mm 120 --min-text-pt 6

Placement presets are IEEE-oriented drafts (single 88.9 mm, double 182 mm); replace
them with the actual template width when known. Font size is the PDF span size, a
close proxy for point size but not a glyph-height measurement. A PASS here is not a
visual, scientific, or publisher approval: inspect the rendered figure as well.
Requires PyMuPDF and Pillow (pip install pymupdf pillow).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

import pymupdf
from PIL import Image

PRESETS_MM = {"single": 88.9, "double": 182.0, "none": None}
PT_PER_MM = 72 / 25.4
TEX_SLACK = 72 / 72.27  # 8 TeX pt = 7.97 PDF pt; do not flag that rounding
MATH_FONT = re.compile(r"^(CM(MI|SY|EX|R)|MSBM|MSAM|STIX.*Math|LMMath|Latin Modern Math)", re.I)


def positive(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Value must be positive and finite")
    return number


def check(path: Path, placed_mm: float | None, min_text: float, target_text: float,
          min_ppi: float, max_margin_mm: float) -> dict:
    failures, warnings = [], []
    with pymupdf.open(path) as doc:
        if len(doc) != 1:
            warnings.append(f"PDF has {len(doc)} pages; only page 1 is checked")
        page = doc[0]
        width_mm, height_mm = page.rect.width / PT_PER_MM, page.rect.height / PT_PER_MM
        scale = (placed_mm / width_mm) if placed_mm else 1.0
        if placed_mm and not 0.98 <= scale <= 1.02:
            warnings.append(f"Artwork is scaled by {scale:.3f} in placement; design at final size where possible")

        spans = [s for b in page.get_text("dict")["blocks"] if "lines" in b
                 for line in b["lines"] for s in line["spans"] if s["text"].strip()]
        sized = sorted(({"text": s["text"].strip()[:40], "font": s["font"],
                         "final_pt": round(s["size"] * scale, 2),
                         "math": bool(MATH_FONT.match(s["font"].split("+")[-1]))} for s in spans),
                       key=lambda x: x["final_pt"])
        text_only = [s for s in sized if not s["math"]]
        smallest_text = text_only[0]["final_pt"] if text_only else None
        smallest_any = sized[0]["final_pt"] if sized else None
        if smallest_text is not None and smallest_text < min_text * TEX_SLACK - 0.01:
            failures.append(f"Smallest non-math text {smallest_text} pt at final size is below {min_text} pt")
        elif smallest_text is not None and smallest_text < target_text * TEX_SLACK - 0.01:
            warnings.append(f"Smallest non-math text {smallest_text} pt is below the {target_text} pt target")
        if smallest_any is not None and smallest_text is not None and smallest_any < min_text * 0.7:
            warnings.append(f"Math indices reach {smallest_any} pt at final size; inspect sub/superscripts")

        fonts = []
        for xref, ext, ftype, basefont, *_ in page.get_fonts(full=True):
            embedded = ftype == "Type3" or ext not in ("", "n/a")  # Type 3 glyphs live in the PDF
            fonts.append({"name": basefont, "type": ftype, "embedded": embedded})
            if not embedded:
                failures.append(f"Font not embedded: {basefont}")
            if ftype == "Type3":
                warnings.append(f"Type 3 font {basefont}: many venues reject it; set pdf.fonttype 42 or use TeX fonts")

        drawings = page.get_drawings()
        rasters = []
        for img in page.get_images(full=True):
            xref, width_px, height_px = img[0], img[2], img[3]
            for rect in page.get_image_rects(xref):
                placed_in = rect.width * scale / 72
                ppi = width_px / placed_in if placed_in > 0 else float("inf")
                rasters.append({"xref": xref, "pixels": [width_px, height_px],
                                "placed_mm": [round(rect.width * scale / PT_PER_MM, 2),
                                              round(rect.height * scale / PT_PER_MM, 2)],
                                "effective_ppi": round(ppi, 1), "soft_mask": bool(img[1])})
                if ppi < min_ppi:
                    warnings.append(f"Raster xref {xref} is {ppi:.0f} ppi at placement (< {min_ppi:.0f}); "
                                    "acceptable only for deliberately rasterized dense data")

        # Measure visible whitespace on a render: vector bounding boxes are unreliable for
        # background patches, clip paths, and tiling patterns (e.g. hatching).
        dpi = 200
        pix = page.get_pixmap(dpi=dpi, alpha=False, colorspace=pymupdf.csGRAY)
        gray = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        ink = gray.point(lambda v: 255 if v < 245 else 0).getbbox()  # (x0, y0, x1, y1) exclusive
        margins = None
        if ink is None:
            failures.append("Page renders blank")
        else:
            mm_per_px = 25.4 / dpi * scale
            margins = {"left": round(ink[0] * mm_per_px, 2), "top": round(ink[1] * mm_per_px, 2),
                       "right": round((pix.width - ink[2]) * mm_per_px, 2),
                       "bottom": round((pix.height - ink[3]) * mm_per_px, 2)}
            wide = [k for k, v in margins.items() if v > max_margin_mm]
            if wide:
                warnings.append(f"Outer whitespace above {max_margin_mm} mm on {', '.join(wide)}; consider cropping")
            # A full-bleed background rectangle hides real whitespace; report it rather than pass silently.
            touching = [k for k, v in margins.items() if v < 0.15]
            if touching:
                warnings.append(f"Content touches the {', '.join(touching)} edge(s); "
                                "check visually for clipped strokes, ticks, or labels")

        if not spans and drawings:
            warnings.append("No extractable text but vector paths exist: text may be outlined")
        if not spans and rasters and not drawings:
            warnings.append("Raster-only page: labels are not vector text and cannot be measured here")

    return {
        "file": str(path.resolve()),
        "page_mm": [round(width_mm, 2), round(height_mm, 2)],
        "placed_width_mm": placed_mm, "placement_scale": round(scale, 4),
        "final_size_mm": [round(width_mm * scale, 2), round(height_mm * scale, 2)],
        "smallest_text_pt": smallest_text, "smallest_any_text_pt_including_math": smallest_any,
        "smallest_spans": sized[:6],
        "fonts": fonts, "vector_paths": len(drawings), "text_spans": len(spans),
        "rasters": rasters, "margins_mm": margins, "margin_method": "non-white pixels on a 200 dpi render",
        "thresholds": {"min_text_pt": min_text, "target_text_pt": target_text,
                       "min_ppi": min_ppi, "max_margin_mm": max_margin_mm},
        "failures": failures, "warnings": warnings,
        "mechanical_result": "FAIL" if failures else ("PASS with warnings" if warnings else "PASS"),
        "manual_review_required": "Render at final size; check collisions, clipping, connector meaning, colour",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--placement", choices=PRESETS_MM, default="none",
                       help="single/double column preset, or none to check at native size (default)")
    group.add_argument("--width-mm", type=positive, help="actual placed width in mm")
    parser.add_argument("--min-text-pt", type=positive, default=6.0,
                        help="FAIL below this final-size text size (default 6; local convention)")
    parser.add_argument("--target-text-pt", type=positive, default=8.0,
                        help="WARN below this final-size text size (default 8)")
    parser.add_argument("--min-ppi", type=positive, default=300,
                        help="WARN when a raster layer is below this effective ppi (default 300)")
    parser.add_argument("--max-margin-mm", type=positive, default=3.0)
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    placed = args.width_mm if args.width_mm else PRESETS_MM[args.placement]
    if args.json_path and args.json_path.resolve() == args.pdf.resolve():
        parser.error("JSON output must not overwrite the input PDF")
    result = check(args.pdf, placed, args.min_text_pt, args.target_text_pt, args.min_ppi, args.max_margin_mm)
    encoded = json.dumps(result, indent=2, ensure_ascii=False)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if args.json_path:
        args.json_path.parent.mkdir(parents=True, exist_ok=True)
        args.json_path.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    raise SystemExit(1 if result["failures"] else 0)


if __name__ == "__main__":
    main()
