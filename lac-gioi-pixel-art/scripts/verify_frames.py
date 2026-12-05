"""Audit a directory of individual transparent pixel sprite frames."""

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


def cell_size(value):
    try:
        width, height = (int(part) for part in value.lower().split("x"))
    except ValueError as error:
        raise argparse.ArgumentTypeError("Use WIDTHxHEIGHT, for example 232x232.") from error
    if min(width, height) <= 0:
        raise argparse.ArgumentTypeError("Cell dimensions must be positive.")
    return width, height


def audit_frame(path, expected_cell):
    with Image.open(path) as source:
        if source.format != "PNG":
            raise ValueError(f"{path.name}: expected a PNG")
        if getattr(source, "n_frames", 1) != 1:
            raise ValueError(f"{path.name}: expected one frame per PNG")
        frame = source.convert("RGBA")

    errors = []
    if expected_cell and frame.size != expected_cell:
        errors.append(f"cell {frame.size} does not match {expected_cell}")
    alpha = frame.getchannel("A")
    values = set(alpha.tobytes())
    if values != {0, 255}:
        errors.append("expected a visible sprite, transparent margin and hard alpha")
    bounds = alpha.getbbox()
    if bounds and (bounds[0] == 0 or bounds[1] == 0 or
                   bounds[2] == frame.width or bounds[3] == frame.height):
        errors.append("sprite touches a cell edge")
    # Transparent storage RGB should not make otherwise identical drawings unique.
    rendered = Image.new("RGBA", frame.size)
    rendered.alpha_composite(frame)
    digest = hashlib.sha256(rendered.tobytes()).hexdigest()
    return digest, frame.size, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--glob", default="*.png", dest="pattern")
    parser.add_argument("--count", type=int)
    parser.add_argument("--cell", type=cell_size)
    args = parser.parse_args()
    files = sorted(path for path in args.directory.glob(args.pattern) if path.is_file())
    errors = []
    if not files:
        errors.append("No matching files.")
    if args.count is not None and len(files) != args.count:
        errors.append(f"Expected {args.count} files; found {len(files)}.")

    drawings = {}
    sizes = set()
    for path in files:
        try:
            digest, size, problems = audit_frame(path, args.cell)
        except (OSError, ValueError) as error:
            errors.append(f"{path.name}: {error}")
            continue
        drawings.setdefault(digest, []).append(path.name)
        sizes.add(size)
        errors.extend(f"{path.name}: {problem}" for problem in problems)
    if len(sizes) > 1:
        errors.append("Files have different cell dimensions.")

    print(json.dumps({
        "ok": not errors,
        "files": len(files),
        "distinct_drawings": len(drawings),
        "duplicate_groups": [names for names in drawings.values() if len(names) > 1],
        "cell_dimensions": sorted(sizes),
        "errors": errors,
    }, indent=2, ensure_ascii=False))
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
