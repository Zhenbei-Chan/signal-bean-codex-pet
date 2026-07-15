from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


KEY = (255, 0, 255)
THRESHOLD = 40


def is_key(pixel: tuple[int, int, int]) -> bool:
    return sum((channel - key) ** 2 for channel, key in zip(pixel, KEY)) <= THRESHOLD**2


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crop generator-added margins around a magenta sprite strip."
    )
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    with Image.open(args.input) as opened:
        image = opened.convert("RGB")

    pixels = image.load()
    qualifying_rows: list[int] = []
    minimum_key_pixels = max(1, round(image.width * 0.15))
    for y in range(image.height):
        key_pixels = sum(1 for x in range(image.width) if is_key(pixels[x, y]))
        if key_pixels >= minimum_key_pixels:
            qualifying_rows.append(y)

    if not qualifying_rows:
        raise SystemExit("could not find a magenta strip band")

    top = min(qualifying_rows)
    bottom = max(qualifying_rows) + 1
    cropped = image.crop((0, top, image.width, bottom))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cropped.save(args.output, "PNG")
    print(f"cropped {image.size} to {cropped.size}: {args.output}")


if __name__ == "__main__":
    main()
