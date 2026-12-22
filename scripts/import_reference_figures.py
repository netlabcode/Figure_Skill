"""Import explicitly mapped reference artwork without modifying manuscripts.

Run from any directory: python scripts/import_reference_figures.py
Dependencies: pymupdf, Pillow; Poppler pdftoppm is preferred for previews.
The manifest is curated from manuscript figure blocks, not guessed filenames.
Existing byte-identical originals are reused; changed originals require --refresh.

Two entry kinds are supported:
- File figures: "asset" is the included graphics file; its block is found by filename.
- Inline TikZ figures: "inline_label" names the figure's \\label, "compiled_pdf" the
  manuscript PDF, and "caption_search" the first words of the caption. The figure
  region above the caption is cropped (vector content preserved) into original.pdf,
  and the TikZ block itself is retained as figure-context.tex and source/inline-figure.tex.
  The crop reflects the compiled PDF, which may predate later edits of the .tex.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

import pymupdf
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_original(source: Path, destination: Path, refresh: bool) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and digest(source) != digest(destination) and not refresh:
        raise RuntimeError(f"Changed original: {destination}; review then use --refresh")
    if not destination.exists() or digest(source) != digest(destination):
        shutil.copy2(source, destination)
    if digest(source) != digest(destination):
        raise RuntimeError(f"Copy verification failed: {destination}")


def relative_source(root: Path, relative: str) -> Path:
    if Path(relative).is_absolute():
        raise ValueError(f"Manifest entries must be relative paths: {relative}")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Source path escapes its root: {relative}")
    if not path.is_file():
        raise FileNotFoundError(path)
    return path


def render_pdf(source: Path, destination: Path) -> str:
    poppler = shutil.which("pdftoppm")
    if poppler:
        result = subprocess.run(
            [poppler, "-f", "1", "-singlefile", "-scale-to", "2000", "-png",
             str(source), str(destination.with_suffix(""))],
            capture_output=True, text=True, timeout=90,
        )
        if result.returncode:
            raise RuntimeError(result.stderr[-2000:])
        return "Poppler pdftoppm, first page, longest side 2000 px"
    with pymupdf.open(source) as doc:
        page = doc[0]
        scale = 2000 / max(page.rect.width, page.rect.height)
        page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False).save(destination)
    return "PyMuPDF fallback, first page, longest side 2000 px"


def crop_inline_figure(compiled: Path, caption_search: str, destination: Path, refresh: bool) -> dict:
    """Crop the figure drawn above a caption in a compiled manuscript into a one-page PDF."""
    with pymupdf.open(compiled) as doc:
        hits = [(page.number, rect) for page in doc for rect in page.search_for(caption_search)]
        if len(hits) != 1:
            raise ValueError(f"Expected one caption match for {caption_search!r}, got {len(hits)}")
        number, caption = hits[0]
        page = doc[number]
        shapes = [d["rect"] for d in page.get_drawings() if d["rect"].y1 <= caption.y0 + 1]
        shapes += [page.get_image_bbox(img) for img in page.get_images(full=True)]
        shapes = [r for r in shapes if r.is_valid and not r.is_empty and r.y1 <= caption.y0 + 1]
        if not shapes:
            raise ValueError(f"No drawn figure content above caption on page {number + 1}")
        region = pymupdf.Rect(shapes[0])
        for rect in shapes[1:]:
            region |= rect
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                box = pymupdf.Rect(line["bbox"])
                centre_y = (box.y0 + box.y1) / 2
                if region.y0 - 12 <= centre_y < caption.y0 - 1 and region.x0 - 12 <= box.x0 <= region.x1 + 12:
                    region |= box
        region = (region + (-1.5, -1.5, 1.5, 1.5)) & page.rect
        region.y1 = min(region.y1, caption.y0 - 1)
        out = pymupdf.open()
        target = out.new_page(width=region.width, height=region.height)
        target.show_pdf_page(target.rect, doc, number, clip=region)
        temporary = destination.with_suffix(".tmp.pdf")
        out.save(temporary, garbage=4, deflate=True, no_new_id=True)
        out.close()
    if destination.exists() and digest(temporary) != digest(destination) and not refresh:
        temporary.unlink()
        raise RuntimeError(f"Changed inline crop: {destination}; review then use --refresh")
    temporary.replace(destination)
    return {"compiled_page": number + 1, "crop_box_pt": [round(v, 2) for v in region]}


def import_figure(item: dict, manifest: dict, refresh: bool) -> dict:
    if not re.fullmatch(r"[a-z0-9-]+", item["id"]):
        raise ValueError("Invalid figure ID")
    source_root = Path(manifest["sources"][item["source"]])
    out = ROOT / "references" / "examples" / item["id"]
    out.mkdir(parents=True, exist_ok=True)
    context_file = relative_source(source_root, item["context"])
    blocks = re.findall(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}",
                        context_file.read_text(encoding="utf-8-sig"), re.S)
    inline = "inline_label" in item
    if inline:
        source = relative_source(source_root, item["compiled_pdf"])
        key = "\\label{" + item["inline_label"] + "}"
        original = out / "original.pdf"
        crop = crop_inline_figure(source, item["caption_search"], original, refresh)
    else:
        source = relative_source(source_root, item["asset"])
        key = source.name
        original = out / ("original" + source.suffix.lower())
        copy_original(source, original, refresh)
    blocks = [b for b in blocks if key in b]
    if len(blocks) != 1:
        raise ValueError(f"Expected exactly one figure block for {key}, got {len(blocks)}")
    (out / "figure-context.tex").write_text(blocks[0] + "\n", encoding="utf-8")
    record = dict(item, source_path=str(source), sha256=digest(original),
                  imported_on=datetime.now(timezone(timedelta(hours=7))).date().isoformat(), context_path=str(context_file),
                  context_sha256=digest(context_file), source_copies=[], transparent_components=[])
    if inline:
        record.update(crop, compiled_pdf_sha256=digest(source), construction="inline TikZ in manuscript source")
        dest = out / "source" / "inline-figure.tex"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(blocks[0] + "\n", encoding="utf-8")
        record["source_copies"].append({"path": "source/inline-figure.tex", "sha256": digest(dest),
                                         "note": "TikZ block only; needs the manuscript preamble (colors, libraries)"})
    for relative in item.get("source_files", []):
        source_file = relative_source(source_root, relative)
        dest = out / "source" / relative
        copy_original(source_file, dest, refresh)
        record["source_copies"].append({"path": str(dest.relative_to(out)).replace("\\", "/"),
                                         "sha256": digest(dest)})
    if original.suffix == ".pdf":
        with pymupdf.open(original) as doc:
            if len(doc) != 1:
                raise ValueError(f"Expected a standalone one-page figure: {source}")
            page = doc[0]
            record["page_mm"] = [round(v * 25.4 / 72, 3) for v in (page.rect.width, page.rect.height)]
            spans = [s for b in page.get_text("dict")["blocks"] if "lines" in b
                     for line in b["lines"] for s in line["spans"] if s["text"].strip()]
            record["minimum_pdf_text_pt"] = round(min(s["size"] for s in spans), 3) if spans else None
            record["text_characters"] = len(page.get_text())
            record["font_names"] = sorted({s["font"] for s in spans})
            record["raster_image_count"] = len(page.get_images())
            for xref, smask, width, height, *_ in page.get_images():
                if not smask:
                    continue
                # Reconstruct the existing image and its alpha mask; no generative edit.
                base = pymupdf.Pixmap(doc, xref)
                mask = pymupdf.Pixmap(doc, smask)
                pix = pymupdf.Pixmap(base, mask)
                component = out / f"component-xref-{xref}.png"
                pix.save(component)
                with Image.open(component) as image:
                    alpha = image.getchannel("A")
                    info = {"file": component.name, "source_xref": xref, "mask_xref": smask,
                            "pixel_size": [width, height], "alpha_extrema": list(alpha.getextrema()),
                            "visible_bbox": list(alpha.getbbox()) if alpha.getbbox() else None,
                            "sha256": digest(component)}
                record["transparent_components"].append(info)
        record["preview_renderer"] = render_pdf(original, out / "preview.png")
    else:
        with Image.open(original) as image:
            record["pixel_size"] = list(image.size)
            record["image_mode"] = image.mode
            image.thumbnail((2000, 2000))
            image.convert("RGB").save(out / "preview.png")
        record["preview_renderer"] = "Pillow preview; original raster retained unchanged"
    (out / "provenance.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def gallery(records: list[dict]) -> None:
    fontpath = Path("C:/Windows/Fonts/arial.ttf")
    font = ImageFont.truetype(str(fontpath), 25) if fontpath.exists() else ImageFont.load_default()
    for group in range((len(records) + 2) // 3):
        sheet = Image.new("RGB", (1800, 1100), "#e9edf2")
        draw = ImageDraw.Draw(sheet)
        for col, item in enumerate(records[group * 3:group * 3 + 3]):
            x = col * 600
            draw.rectangle((x + 10, 10, x + 590, 1090), fill="white")
            draw.text((x + 25, 28), item["id"], fill="#163248", font=font)
            with Image.open(ROOT / "references/examples" / item["id"] / "preview.png") as im:
                im.thumbnail((550, 980))
                sheet.paste(im, (x + (600 - im.width) // 2, 90 + (980 - im.height) // 2))
        sheet.save(ROOT / "references/examples" / f"contact-sheet-{group + 1}.png")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Replace changed imported originals after review")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    records = []
    for item in manifest["figures"]:
        record = import_figure(item, manifest, args.refresh)
        records.append(record)
        print(f"Imported {item['id']}: {record['sha256'][:12]}")
    gallery(records)
    (ROOT / "references/extraction-report.json").write_text(
        json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Verified {len(records)} original copies and generated previews.")


if __name__ == "__main__":
    main()
