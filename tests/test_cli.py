import xml.etree.ElementTree as ET

import pytest
from PIL import Image

from png2svg.cli import main


def test_cli_creates_svg(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.svg"

    Image.new("RGB", (40, 40), (255, 0, 0)).save(input_path)

    main([str(input_path), str(output_path)])

    assert output_path.exists()


def test_cli_accepts_custom_radius(tmp_path):
    input_path = tmp_path / "input.png"
    default_output = tmp_path / "default.svg"
    custom_output = tmp_path / "custom.svg"

    Image.new("RGB", (40, 40), (0, 255, 0)).save(input_path)

    main([str(input_path), str(default_output)])

    main(
        [
            str(input_path),
            str(custom_output),
            "--radius",
            "10",
        ]
    )

    default_polygons = ET.parse(default_output).findall(".//{*}polygon")

    custom_polygons = ET.parse(custom_output).findall(".//{*}polygon")

    assert 0 < len(custom_polygons) < len(default_polygons)


def test_cli_rejects_invalid_radius(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.svg"

    with pytest.raises(SystemExit) as error:
        main(
            [
                str(input_path),
                str(output_path),
                "--radius",
                "-5",
            ]
        )

    assert error.value.code == 2


def test_cli_help(capsys):
    with pytest.raises(SystemExit) as error:
        main(["--help"])

    assert error.value.code == 0
    assert "--radius" in capsys.readouterr().out


def test_cli_missing_input(tmp_path):
    input_path = tmp_path / "missing.png"
    output_path = tmp_path / "output.svg"

    with pytest.raises(SystemExit) as error:
        main([str(input_path), str(output_path)])

    assert error.value.code == 2
    assert not output_path.exists()


@pytest.mark.parametrize("radius", ["0", "nan", "inf"])
def test_cli_rejects_other_invalid_radii(tmp_path, radius):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.svg"

    with pytest.raises(SystemExit) as error:
        main(
            [
                str(input_path),
                str(output_path),
                "--radius",
                radius,
            ]
        )

    assert error.value.code == 2
