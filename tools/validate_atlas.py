from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image


COLUMNS = 8
ROWS = 11
CELL_WIDTH = 192
CELL_HEIGHT = 208
EXPECTED_SIZE = (COLUMNS * CELL_WIDTH, ROWS * CELL_HEIGHT)
FRAME_COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
NEUTRAL_LOOK_FRAME = (0, 6)


def nontransparent_pixels(image: Image.Image) -> int:
    return sum(image.getchannel("A").histogram()[1:])


def validate(path: Path) -> dict[str, object]:
    errors: list[str] = []
    warnings: list[str] = []

    with Image.open(path) as opened:
        source_format = opened.format
        source_mode = opened.mode
        image = opened.convert("RGBA")

    if image.size != EXPECTED_SIZE:
        errors.append(
            f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}, "
            f"got {image.width}x{image.height}"
        )
    if source_format not in {"PNG", "WEBP"}:
        errors.append(f"expected PNG or WEBP, got {source_format}")
    if "A" not in source_mode:
        errors.append(f"expected an alpha channel, got mode {source_mode}")

    if image.size == EXPECTED_SIZE:
        for row, frame_count in enumerate(FRAME_COUNTS):
            for column in range(COLUMNS):
                left = column * CELL_WIDTH
                top = row * CELL_HEIGHT
                cell = image.crop((left, top, left + CELL_WIDTH, top + CELL_HEIGHT))
                pixel_count = nontransparent_pixels(cell)
                is_used = column < frame_count or (row, column) == NEUTRAL_LOOK_FRAME
                if is_used and pixel_count < 50:
                    errors.append(f"used cell row={row} column={column} is empty")
                elif not is_used and pixel_count > 0:
                    warnings.append(
                        f"unused cell row={row} column={column} contains {pixel_count} visible pixels"
                    )

    return {
        "ok": not errors,
        "file": path.name,
        "format": source_format,
        "mode": source_mode,
        "width": image.width,
        "height": image.height,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a Codex v2 pet atlas.")
    parser.add_argument("atlas", type=Path)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()

    result = validate(args.atlas.expanduser().resolve())
    output = json.dumps(result, ensure_ascii=False, indent=2)
    print(output)
    if args.json_out is not None:
        args.json_out.write_text(output + "\n", encoding="utf-8")
    if not result["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
