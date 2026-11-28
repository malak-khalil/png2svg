import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import tempfile
    from pathlib import Path

    import marimo as mo

    from png2svg.wallpaper import convert_png_to_svg

    return Path, convert_png_to_svg, mo, tempfile


@app.cell
def _(mo):
    mo.md("""
    # PNG to SVG Wallpaper Converter

    Transform a PNG image into a hexagonal SVG wallpaper.

    Upload an image and select the desired hexagon radius.
    """)
    return


@app.cell
def _(mo):
    uploader = mo.ui.file(
        filetypes=[".png"],
        multiple=False,
        label="Upload a PNG image",
    )

    radius = mo.ui.slider(
        start=2,
        stop=30,
        step=1,
        value=5,
        show_value=True,
        label="Hexagon radius (pixels)",
    )

    mo.vstack([uploader, radius])
    return radius, uploader


@app.cell
def _(mo, uploader):
    mo.stop(
        not uploader.value,
        mo.md("Please upload a PNG image to begin."),
    )

    png_data = uploader.value[0].contents

    mo.vstack(
        [
            mo.md("## Original image"),
            mo.image(src=png_data, width=400),
        ]
    )
    return (png_data,)


@app.cell
def _(Path, convert_png_to_svg, png_data, radius, tempfile):
    with tempfile.TemporaryDirectory() as directory:
        input_path = Path(directory) / "input.png"
        output_path = Path(directory) / "output.svg"

        input_path.write_bytes(png_data)

        convert_png_to_svg(
            input_path,
            output_path,
            radius=radius.value,
        )

        svg_data = output_path.read_bytes()
    return (svg_data,)


@app.cell
def _(mo, svg_data):
    mo.vstack(
        [
            mo.md("## Generated SVG wallpaper"),
            mo.image(src=svg_data, width=400),
            mo.download(
                data=svg_data,
                filename="wallpaper.svg",
                mimetype="image/svg+xml",
                label="Download SVG",
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
