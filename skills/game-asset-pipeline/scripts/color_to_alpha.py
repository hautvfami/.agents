#!/usr/bin/env python3
"""Convert a known solid background color into reconstructed RGBA pixels."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


def parse_color(value: str) -> tuple[float, float, float]:
    text = value.strip().removeprefix("#")
    if len(text) != 6:
        raise argparse.ArgumentTypeError("color must be a six-digit RGB hex value")
    try:
        return tuple(int(text[offset : offset + 2], 16) / 255 for offset in (0, 2, 4))
    except ValueError as error:
        raise argparse.ArgumentTypeError("color must be a six-digit RGB hex value") from error


def channel_alpha(pixel: float, background: float) -> float:
    if pixel > background:
        return (pixel - background) / (1 - background) if background < 1 else 0
    if pixel < background:
        return (background - pixel) / background if background > 0 else 0
    return 0


def reconstruct(
    pixel: tuple[int, int, int, int],
    background: tuple[float, float, float],
    cutoff: float,
) -> tuple[int, int, int, int]:
    rgb = tuple(value / 255 for value in pixel[:3])
    alpha = max(channel_alpha(value, key) for value, key in zip(rgb, background))
    alpha *= pixel[3] / 255
    if alpha <= cutoff:
        return (0, 0, 0, 0)
    foreground = tuple(
        min(1.0, max(0.0, (value - (1 - alpha) * key) / alpha))
        for value, key in zip(rgb, background)
    )
    return tuple(round(value * 255) for value in foreground) + (round(alpha * 255),)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--background", required=True, type=parse_color, help="RGB hex, for example FF00FF")
    parser.add_argument("--cutoff", type=float, default=0.01, help="Alpha values at or below this become transparent")
    args = parser.parse_args()
    if not 0 <= args.cutoff < 1:
        parser.error("cutoff must be at least 0 and less than 1")

    source = Image.open(args.input).convert("RGBA")
    output = Image.new("RGBA", source.size)
    pixels = (
        source.get_flattened_data()
        if hasattr(source, "get_flattened_data")
        else source.getdata()
    )
    output.putdata([reconstruct(pixel, args.background, args.cutoff) for pixel in pixels])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output.save(args.output)


if __name__ == "__main__":
    main()
