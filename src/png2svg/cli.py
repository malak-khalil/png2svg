import argparse
import math
from pathlib import Path

from png2svg.wallpaper import convert_png_to_svg


def main(argv: list[str] | None = None) -> None:
    """Convert a PNG image into a hexagonal SVG wallpaper."""
    parser = argparse.ArgumentParser(
        description="Convert PNG images into hexagonal SVG wallpapers."
    )

    parser.add_argument(
        "input",
        type=Path,
        help="Path to the input PNG image",
    )

    parser.add_argument(
        "output",
        type=Path,
        help="Path to the output SVG file",
    )

    parser.add_argument(
        "--radius",
        type=float,
        default=5,
        help="Hexagon radius in pixels (default: 5)",
    )

    args = parser.parse_args(argv)

    if not math.isfinite(args.radius) or args.radius <= 0:
        parser.error("Hexagon radius must be finite and positive")

    try:
        convert_png_to_svg(
            args.input,
            args.output,
            radius=args.radius,
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
