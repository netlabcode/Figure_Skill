"""Grouped bar/point plot template for manuscripts, exported at final placement size.

Input is a tidy CSV with one row per observation:
    group,series,unit,value
    IEEE-39,Method A,seed0,68
group  -> x-axis category          series -> bar colour / legend entry
unit   -> independent observational unit (seed, subject, run); optional but recommended
value  -> the measured quantity

The bar shows the mean over units; the whisker shows --error (sd, se, ci95, range, none).
Individual units are overlaid as points when n <= --points-max. A JSON build record with
inputs, hash, versions, n per bar and the error definition is written next to the PDF;
paste the error definition and n into the caption.

Examples:
  python scripts/plot_template.py data.csv --out figures/fig03-transfer.pdf \
      --ylabel "Projects built" --error range --placement single --height-mm 60
  python scripts/plot_template.py --demo --out demo/fig-demo.pdf   # synthetic, watermarked

Adapt rather than force: for paired designs, distributions, or time series, change the
geometry (lines joining units, violins, lines with bands). Bars need a zero baseline.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STYLE = ROOT / "assets" / "mplstyle" / "manuscript.mplstyle"
PRESETS_MM = {"single": 88.9, "double": 182.0}
MM = 1 / 25.4
T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262,
       10: 2.228, 15: 2.131, 20: 2.086, 30: 2.042}


def t95(df: int) -> float:
    keys = [k for k in sorted(T95) if k <= df]
    return T95[keys[-1]] if keys else T95[1]  # conservative step-down between table entries


def read_rows(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    missing = {"group", "series", "value"} - set(rows[0] if rows else {})
    if missing:
        raise SystemExit(f"CSV is missing column(s): {', '.join(sorted(missing))}")
    clean = []
    for i, row in enumerate(rows, start=2):
        try:
            value = float(row["value"])
        except ValueError:
            raise SystemExit(f"Line {i}: value {row['value']!r} is not numeric; fix or remove it explicitly")
        if not math.isfinite(value):
            raise SystemExit(f"Line {i}: non-finite value; handle missing data before plotting")
        clean.append({"group": row["group"], "series": row["series"],
                      "unit": row.get("unit") or f"row{i}", "value": value})
    return clean


def demo_rows() -> list[dict]:
    import random
    rng = random.Random(7)
    rows = []
    for g, base in [("Case 1", 70), ("Case 2", 85), ("Case 3", 175)]:
        for s, factor in [("Method A", 1.0), ("Method B", 1.8)]:
            for seed in range(3):
                rows.append({"group": g, "series": s, "unit": f"seed{seed}",
                             "value": round(base * factor * rng.uniform(0.85, 1.15), 1)})
    return rows


def summarize(values: list[float], error: str) -> tuple[float, float, float]:
    mean = statistics.fmean(values)
    n = len(values)
    if error == "none" or n == 1:
        return mean, 0.0, 0.0
    if error == "range":
        return mean, mean - min(values), max(values) - mean
    sd = statistics.stdev(values)
    half = {"sd": sd, "se": sd / math.sqrt(n), "ci95": t95(n - 1) * sd / math.sqrt(n)}[error]
    return mean, half, half


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv", type=Path, nargs="?")
    parser.add_argument("--demo", action="store_true", help="synthetic data, watermarked ILLUSTRATIVE")
    parser.add_argument("--out", type=Path, required=True, help="output PDF path")
    size = parser.add_mutually_exclusive_group()
    size.add_argument("--placement", choices=PRESETS_MM, default="single")
    size.add_argument("--width-mm", type=float)
    parser.add_argument("--height-mm", type=float, default=58)
    parser.add_argument("--ylabel", default="Value")
    parser.add_argument("--xlabel", default="")
    parser.add_argument("--error", choices=["sd", "se", "ci95", "range", "none"], default="sd")
    parser.add_argument("--points-max", type=int, default=10, help="overlay units when n <= this")
    parser.add_argument("--group-order", help="comma-separated x order (default: first appearance)")
    parser.add_argument("--series-order", help="comma-separated legend order")
    args = parser.parse_args()
    if bool(args.csv) == args.demo:
        parser.error("give a CSV file or --demo, not both")

    rows = demo_rows() if args.demo else read_rows(args.csv)
    groups = args.group_order.split(",") if args.group_order else list(dict.fromkeys(r["group"] for r in rows))
    series = args.series_order.split(",") if args.series_order else list(dict.fromkeys(r["series"] for r in rows))
    cells: dict[tuple[str, str], dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        cells[(r["group"], r["series"])][r["unit"]].append(r["value"])

    plt.style.use(STYLE)
    width_mm = args.width_mm or PRESETS_MM[args.placement]
    fig, ax = plt.subplots(figsize=(width_mm * MM, args.height_mm * MM))
    bar_w = 0.8 / len(series)
    hatches = ["", "///", "...", "xxx", "\\\\\\", "++"]  # non-colour cue for grayscale reading
    record_cells = []
    for j, s in enumerate(series):
        for i, g in enumerate(groups):
            units = cells.get((g, s))
            if not units:
                continue
            # Replicate rows of the same unit are averaged first: n counts units, not rows.
            values = [statistics.fmean(v) for v in units.values()]
            mean, lo, hi = summarize(values, args.error)
            x = i - 0.4 + bar_w * (j + 0.5)
            color = f"C{j}"
            ax.bar(x, mean, bar_w * 0.92, color=color, edgecolor="black", linewidth=0.4,
                   hatch=hatches[j % len(hatches)], label=s if i == 0 else None, zorder=2)
            if args.error != "none" and len(values) > 1:
                ax.errorbar(x, mean, yerr=[[lo], [hi]], fmt="none", ecolor="black", elinewidth=0.7, zorder=3)
            if len(values) <= args.points_max:
                offsets = [(k - (len(values) - 1) / 2) * bar_w * 0.15 for k in range(len(values))]
                ax.scatter([x + o for o in offsets], values, s=5, color="white", edgecolor="black",
                           linewidth=0.4, zorder=4)
            record_cells.append({"group": g, "series": s, "n_units": len(values), "mean": mean,
                                 "error_low": lo, "error_high": hi})
    ax.set_xticks(range(len(groups)), groups)
    ax.set_ylabel(args.ylabel)
    if args.xlabel:
        ax.set_xlabel(args.xlabel)
    top = max(c["mean"] + c["error_high"] for c in record_cells)
    top = max(top, max(r["value"] for r in rows if r["group"] in groups and r["series"] in series))
    ax.set_ylim(0, top * 1.06)  # zero baseline (bar length encodes magnitude) plus headroom
    fig.legend(loc="outside upper left", ncols=min(len(series), 3))  # outside: never covers data
    if args.demo:
        fig.text(0.5, 0.5, "ILLUSTRATIVE DATA", ha="center", va="center", fontsize=16,
                 color="0.6", alpha=0.35, rotation=20, zorder=10)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out)
    fig.savefig(args.out.with_suffix(".png"), dpi=300)
    error_text = {"sd": "mean ± s.d.", "se": "mean ± s.e.m.", "ci95": "mean with 95% t-interval",
                  "range": "mean; whiskers span min-max", "none": "mean only"}[args.error]
    ns = sorted({c["n_units"] for c in record_cells})
    record = {
        "output_pdf": str(args.out), "preview_png": str(args.out.with_suffix(".png")),
        "input": "synthetic demo data (not research results)" if args.demo else str(args.csv),
        "input_sha256": None if args.demo else hashlib.sha256(args.csv.read_bytes()).hexdigest(),
        "size_mm": [width_mm, args.height_mm], "error_definition": error_text,
        "n_units_per_bar": ns, "cells": record_cells, "seed": 7 if args.demo else None,
        "caption_hint": f"Bars show {error_text} over n = {'/'.join(map(str, ns))} independent units.",
        "python": platform.python_version(), "matplotlib": matplotlib.__version__,
        "style": str(STYLE.relative_to(ROOT)),
        "command": "python scripts/plot_template.py " + ("--demo" if args.demo else str(args.csv)),
    }
    args.out.with_suffix(".build.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                                                   encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("output_pdf", "size_mm", "error_definition", "caption_hint")},
                     ensure_ascii=True))


if __name__ == "__main__":
    main()
