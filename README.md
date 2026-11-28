# png2svg
Convert raster images into scalable hexagonal SVG wallpapers using Python

# PNG to SVG

## Description

This project was developed as part of the Computer Science refresher course.

The objective is to convert a PNG image into an SVG image composed of colored hexagons. The color of each hexagon is calculated by averaging the RGB values of the pixels located inside it.

The project provides a Python library, a command-line interface and an interactive Marimo notebook.

## Conversion algorithm

The conversion is performed as follows:

1. Load the PNG image using Pillow and convert it to RGB.
2. Get the width and height of the image.
3. Traverse the image using a hexagonal grid.
4. Calculate the average RGB color of the pixels inside each hexagon.
5. Generate an SVG polygon with the calculated color.
6. Combine all the polygons and save the result as an SVG file.

For a hexagon of radius r, the horizontal distance between two centers is sqrt(3) * r, and the vertical distance between two rows is 1.5 * r.

Every second row is shifted horizontally by half the horizontal distance.

Hexagons that do not contain any image pixels are skipped.

The generated SVG has the same dimensions as the original image.

## Example

The following example was generated using a hexagon radius of 20 pixels.

| Original PNG | Generated SVG |
| --- | --- |
| ![Original image](examples/input.png) | ![Converted image](examples/output.svg) |

Hexagons with similar colors blend together, while the hexagonal pattern is more visible in areas where the colors change.

## Installation

### Requirements

- Python 3.12 or later
- uv

Clone the repository:

```bash
git clone https://github.com/malak-khalil/png2svg.git
cd png2svg
```

Install the dependencies:

```bash
uv sync
```

## Usage

### Python library

The conversion function can be imported into another Python program:

```python
from png2svg.wallpaper import convert_png_to_svg

convert_png_to_svg(
    "examples/input.png",
    "result.svg",
    radius=20,
)
```

The function accepts the input image path, the output file path and an optional hexagon radius.

The default radius is 5 pixels.

### Command-line interface

Convert an image using the default radius:

```bash
uv run png2svg examples/input.png result.svg
```

Convert an image using a custom radius:

```bash
uv run png2svg examples/input.png result.svg --radius 20
```

Display the available arguments:

```bash
uv run png2svg --help
```

| Argument | Description |
| --- | --- |
| input | Path to the input PNG image |
| output | Path to the output SVG file |
| --radius | Hexagon radius in pixels (default: 5) |
| --help | Display the help message |

The radius must be finite and positive.

A smaller radius produces more hexagons and preserves more image details. A larger radius produces fewer hexagons and a more visible mosaic effect.

### Marimo notebook

The project also includes an interactive notebook.

To launch it:

```bash
uv run marimo run notebooks/demo.py
```

The notebook allows the user to:

- Upload a PNG image.
- Preview the original image.
- Change the hexagon radius.
- Preview the generated SVG.
- Download the converted image.

The notebook uses the same conversion function as the Python library and the command-line interface.

## Project structure

```text
png2svg/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
├── examples/
│   ├── input.png
│   └── output.svg
├── notebooks/
│   └── demo.py
├── src/
│   └── png2svg/
│       ├── __init__.py
│       ├── cli.py
│       ├── hexagon.py
│       ├── image.py
│       ├── py.typed
│       ├── sampling.py
│       └── wallpaper.py
├── tests/
│   ├── test_cli.py
│   ├── test_hexagon.py
│   ├── test_image.py
│   ├── test_sampling.py
│   └── test_wallpaper.py
├── pyproject.toml
├── uv.lock
└── README.md
```

### Main modules

- `image.py`: loads the input image and converts it to RGB.
- `hexagon.py`: calculates the vertices and generates an SVG polygon.
- `sampling.py`: calculates the average color inside a hexagon.
- `wallpaper.py`: traverses the grid and performs the complete conversion.
- `cli.py`: handles command-line arguments.

## Testing

The tests were written using pytest.

Run all tests:

```bash
uv run pytest
```

The tests cover image loading, hexagon generation, color sampling, SVG conversion and the command-line interface.

Current results:

- 27 passing tests.
- 93.48% code coverage.

A minimum coverage of 90% is configured in pyproject.toml.

## Code quality

Ruff is used for linting and formatting, and mypy is used for static type checking.

Run the following commands:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
```

## Continuous integration and delivery

GitHub Actions is used to automate the project checks and package building.

The CI workflow runs on pull requests and pushes to the main branch. It checks formatting, linting, types, tests and coverage.

The CD workflow runs on pushes to the main branch. It runs the tests, builds the Python package and uploads the distribution files as GitHub Actions artifacts.

The package can also be built locally:

```bash
uv build
```

## Development

The project was developed progressively using GitHub issues, separate branches and pull requests.

Tests were used during development to verify the implemented features and correct bugs.

## Author

Malak Khalil
