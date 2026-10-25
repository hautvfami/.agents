#!/usr/bin/env python3
"""Split a transparent asset sheet into named PNG files.

Fixed cuts are exact and deterministic. Adaptive cuts scan alpha occupancy on
both axes and move each expected separator into a nearby transparent valley,
which avoids slicing artwork that drifted across an ideal grid boundary.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from PIL import Image


def safe_name(value: str, index: int) -> str:
    name = re.sub(r"[^a-zA-Z0-9_-]+", "_", value.strip()).strip("_").lower()
    return name or f"asset_{index + 1:02d}"


def parse_names(raw: str | None, count: int) -> list[str]:
    if raw is None:
        return [f"asset_{index + 1:02d}" for index in range(count)]
    candidate = Path(raw)
    if candidate.is_file():
        values = [line.strip() for line in candidate.read_text().splitlines() if line.strip()]
    else:
        values = [part.strip() for part in raw.split(",") if part.strip()]
    if len(values) != count:
        raise ValueError(f"Expected {count} names, received {len(values)}")
    return [safe_name(value, index) for index, value in enumerate(values)]


def alpha_bbox(image: Image.Image, threshold: int) -> tuple[int, int, int, int] | None:
    alpha = image.getchannel("A")
    if threshold > 0:
        alpha = alpha.point(lambda value: 255 if value > threshold else 0)
    return alpha.getbbox()


def alpha_projections(
    image: Image.Image, threshold: int
) -> tuple[list[int], list[int]]:
    """Return visible-pixel counts for every x column and y row."""
    alpha = image.getchannel("A")
    pixel_reader = getattr(alpha, "get_flattened_data", alpha.getdata)
    pixels = list(pixel_reader())
    x_counts = [0] * image.width
    y_counts = [0] * image.height
    for y in range(image.height):
        offset = y * image.width
        for x in range(image.width):
            if pixels[offset + x] > threshold:
                x_counts[x] += 1
                y_counts[y] += 1
    return x_counts, y_counts


def adaptive_edges(
    length: int,
    slots: int,
    projection: list[int],
    orthogonal_length: int,
    search_ratio: float,
    max_density: float,
) -> list[int]:
    """Find grid separators in low-alpha valleys near ideal boundaries."""
    if slots == 1:
        return [0, length]
    nominal_span = length / slots
    radius = max(2, round(nominal_span * search_ratio))
    max_occupied = max(0, round(orthogonal_length * max_density))
    edges = [0]
    for index in range(1, slots):
        target = round(index * nominal_span)
        low = max(edges[-1] + 1, target - radius)
        high = min(length - 1, target + radius)
        candidates = [
            position
            for position in range(low, high + 1)
            if projection[position] <= max_occupied
        ]
        if candidates:
            runs: list[tuple[int, int]] = []
            start = previous = candidates[0]
            for position in candidates[1:]:
                if position != previous + 1:
                    runs.append((start, previous))
                    start = position
                previous = position
            runs.append((start, previous))
            midpoints = [round((start + end) / 2) for start, end in runs]
            cut = min(midpoints, key=lambda value: abs(value - target))
        else:
            # No fully clear separator exists. Prefer the least destructive
            # scanline, using distance from the ideal cut only as a tie-break.
            cut = min(
                range(low, high + 1),
                key=lambda value: (projection[value], abs(value - target)),
            )
        edges.append(cut)
    edges.append(length)
    return edges


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--rows", type=int, required=True)
    parser.add_argument("--columns", type=int, required=True)
    parser.add_argument("--names", help="Comma-separated names or a text file with one name per slot")
    parser.add_argument("--padding", type=int, default=0, help="Transparent pixels added after trimming")
    parser.add_argument("--alpha-threshold", type=int, default=0, choices=range(256))
    parser.add_argument("--no-trim", action="store_true")
    parser.add_argument(
        "--adaptive-cuts",
        action="store_true",
        help="Move nominal grid cuts into nearby low-alpha rows and columns",
    )
    parser.add_argument(
        "--cut-search-ratio",
        type=float,
        default=0.35,
        help="Fraction of nominal slot size searched on each side (default: 0.35)",
    )
    parser.add_argument(
        "--separator-density",
        type=float,
        default=0.002,
        help="Visible-pixel ratio still treated as a separator (default: 0.002)",
    )
    args = parser.parse_args()

    if args.rows <= 0 or args.columns <= 0 or args.padding < 0:
        parser.error("rows and columns must be positive; padding cannot be negative")
    if not 0 < args.cut_search_ratio < 0.5:
        parser.error("cut-search-ratio must be greater than 0 and less than 0.5")
    if not 0 <= args.separator_density <= 1:
        parser.error("separator-density must be between 0 and 1")

    source = Image.open(args.input).convert("RGBA")
    if not args.adaptive_cuts and (
        source.width % args.columns or source.height % args.rows
    ):
        parser.error("image dimensions must divide exactly by rows and columns")

    count = args.rows * args.columns
    try:
        names = parse_names(args.names, count)
    except ValueError as error:
        parser.error(str(error))

    if args.adaptive_cuts:
        _, y_projection = alpha_projections(source, args.alpha_threshold)
        row_edges = adaptive_edges(
            source.height,
            args.rows,
            y_projection,
            source.width,
            args.cut_search_ratio,
            args.separator_density,
        )
        column_edges_by_row = []
        for row in range(args.rows):
            row_image = source.crop(
                (0, row_edges[row], source.width, row_edges[row + 1])
            )
            x_projection, _ = alpha_projections(row_image, args.alpha_threshold)
            column_edges_by_row.append(
                adaptive_edges(
                    source.width,
                    args.columns,
                    x_projection,
                    row_image.height,
                    args.cut_search_ratio,
                    args.separator_density,
                )
            )
    else:
        slot_width = source.width // args.columns
        slot_height = source.height // args.rows
        column_edges_by_row = [
            [index * slot_width for index in range(args.columns + 1)]
            for _ in range(args.rows)
        ]
        row_edges = [index * slot_height for index in range(args.rows + 1)]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, object] = {
        "source": str(args.input),
        "rows": args.rows,
        "columns": args.columns,
        "adaptive_cuts": args.adaptive_cuts,
        "column_edges_by_row": column_edges_by_row,
        "row_edges": row_edges,
        "assets": [],
    }

    for index, name in enumerate(names):
        row, column = divmod(index, args.columns)
        column_edges = column_edges_by_row[row]
        slot_box = (
            column_edges[column],
            row_edges[row],
            column_edges[column + 1],
            row_edges[row + 1],
        )
        asset = source.crop(slot_box)
        content_box = alpha_bbox(asset, args.alpha_threshold)
        if content_box is None:
            raise RuntimeError(f"Slot {index + 1} ({name}) contains no visible pixels")
        if not args.no_trim:
            asset = asset.crop(content_box)
        if args.padding:
            padded = Image.new(
                "RGBA",
                (asset.width + args.padding * 2, asset.height + args.padding * 2),
                (0, 0, 0, 0),
            )
            padded.alpha_composite(asset, (args.padding, args.padding))
            asset = padded

        filename = f"{name}.png"
        asset.save(args.output_dir / filename)
        manifest["assets"].append(
            {
                "name": name,
                "file": filename,
                "slot": {"row": row, "column": column},
                "source_box": list(slot_box),
                "content_box_in_slot": list(content_box),
                "output_size": [asset.width, asset.height],
            }
        )

    (args.output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
