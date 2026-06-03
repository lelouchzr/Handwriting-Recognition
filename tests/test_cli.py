from pathlib import Path
from unittest.mock import patch

from PIL import Image
from typer.testing import CliRunner

from handwriting.cli import app
from handwriting.exceptions import OCRError

runner = CliRunner()


def test_cli_recognizes_image(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path)])

    assert result.exit_code == 0
    assert "fake recognized text" in result.stdout


def test_cli_writes_result_to_output_file(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    output_path = tmp_path / "result.txt"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--output", str(output_path)])

    assert result.exit_code == 0
    assert output_path.read_text(encoding="utf-8") == "fake recognized text"


def test_cli_rejects_invalid_threshold(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--threshold", "256"])

    assert result.exit_code != 0


def test_cli_accepts_fake_ocr_backend_option(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--ocr-backend", "fake"])

    assert result.exit_code == 0
    assert "fake recognized text" in result.stdout


def test_cli_handles_ocr_error(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    with patch(
        "handwriting.cli.HandwritingRecognizer.recognize",
        side_effect=OCRError("OCR failed"),
    ):
        result = runner.invoke(app, [str(image_path)])

    assert result.exit_code == 1
    assert "Error: OCR failed" in result.stderr


def test_cli_writes_debug_image(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    debug_image_path = tmp_path / "debug.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [str(image_path), "--debug-image", str(debug_image_path)],
    )

    assert result.exit_code == 0
    assert debug_image_path.exists()


def test_cli_writes_debug_regions_image(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    debug_regions_path = tmp_path / "regions.png"
    image = Image.new("RGB", (50, 50), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [str(image_path), "--debug-regions", str(debug_regions_path)],
    )

    assert result.exit_code == 0
    assert debug_regions_path.exists()


def test_cli_accepts_preprocess_mode_option(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [str(image_path), "--preprocess-mode", "grayscale"],
    )

    assert result.exit_code == 0
    assert "fake recognized text" in result.stdout


def test_cli_accepts_deskew_option(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (20, 20), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--deskew"])

    assert result.exit_code == 0
    assert "fake recognized text" in result.stdout


def test_cli_outputs_json_format(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--output-format", "json"])

    assert result.exit_code == 0
    assert '"text": "fake recognized text"' in result.stdout


def test_cli_writes_json_output_file(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    output_path = tmp_path / "result.json"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [
            str(image_path),
            "--output-format",
            "json",
            "--output",
            str(output_path),
        ],
    )

    assert result.exit_code == 0
    assert '"text": "fake recognized text"' in output_path.read_text(encoding="utf-8")


def test_cli_outputs_markdown_format(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--output-format", "markdown"])

    assert result.exit_code == 0
    assert "# Recognition Result" in result.stdout
    assert "fake recognized text" in result.stdout


def test_cli_accepts_segment_regions_option(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(app, [str(image_path), "--segment-regions"])

    assert result.exit_code == 0


def test_cli_accepts_region_segmentation_tuning_options(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [
            str(image_path),
            "--segment-regions",
            "--min-region-area",
            "10",
            "--min-region-width",
            "2",
            "--min-region-height",
            "2",
            "--region-padding",
            "1",
        ],
    )

    assert result.exit_code == 0


def test_cli_accepts_tesseract_tuning_options(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [
            str(image_path),
            "--tesseract-language",
            "fra",
            "--tesseract-psm",
            "6",
        ],
    )

    assert result.exit_code == 0
