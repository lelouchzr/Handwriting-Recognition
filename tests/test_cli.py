import json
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
        "handwriting.cli.workflow.HandwritingRecognizer.recognize",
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


def test_cli_writes_recognition_report(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    report_path = tmp_path / "report.json"
    image = Image.new("RGB", (12, 8), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [str(image_path), "--report", str(report_path)],
    )

    assert result.exit_code == 0
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["input_path"] == str(image_path)
    assert report["image_size"] == [12, 8]
    assert report["preprocess_mode"] == "threshold"
    assert report["deskew"] is False
    assert report["ocr_backend"] == "fake"
    assert report["confidence"] is None
    assert report["region_count"] == 0
    assert report["text_length"] == len("fake recognized text")


def test_cli_batch_writes_one_output_file_per_image(tmp_path: Path) -> None:
    input_dir = tmp_path / "images"
    output_dir = tmp_path / "results"
    input_dir.mkdir()
    Image.new("RGB", (10, 10), color="white").save(input_dir / "a.png")
    Image.new("RGB", (10, 10), color="white").save(input_dir / "b.jpg")

    result = runner.invoke(
        app,
        ["batch", str(input_dir), "--output-dir", str(output_dir)],
    )

    assert result.exit_code == 0
    assert "Processed 2 file(s)" in result.stdout
    assert (output_dir / "a.txt").read_text(encoding="utf-8") == (
        "fake recognized text"
    )
    assert (output_dir / "b.txt").read_text(encoding="utf-8") == (
        "fake recognized text"
    )


def test_cli_batch_writes_summary_report(tmp_path: Path) -> None:
    input_dir = tmp_path / "images"
    output_dir = tmp_path / "results"
    report_path = tmp_path / "batch-report.json"
    input_dir.mkdir()
    Image.new("RGB", (10, 10), color="white").save(input_dir / "a.png")

    result = runner.invoke(
        app,
        [
            "batch",
            str(input_dir),
            "--output-dir",
            str(output_dir),
            "--report",
            str(report_path),
        ],
    )

    assert result.exit_code == 0
    reports = json.loads(report_path.read_text(encoding="utf-8"))
    assert len(reports) == 1
    assert reports[0]["input_path"] == str(input_dir / "a.png")


def test_cli_accepts_preset_option(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    report_path = tmp_path / "report.json"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    result = runner.invoke(
        app,
        [str(image_path), "--preset", "printed", "--report", str(report_path)],
    )

    assert result.exit_code == 0
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["preprocess_mode"] == "threshold"


def test_cli_recognizes_pdf(tmp_path: Path) -> None:
    pdf_path = tmp_path / "document.pdf"
    output_path = tmp_path / "result.md"
    report_path = tmp_path / "report.json"
    first_page = Image.new("RGB", (20, 10), color="white")
    second_page = Image.new("RGB", (20, 10), color="white")
    first_page.save(pdf_path, save_all=True, append_images=[second_page])

    result = runner.invoke(
        app,
        [
            str(pdf_path),
            "--output-format",
            "markdown",
            "--output",
            str(output_path),
            "--report",
            str(report_path),
        ],
    )

    assert result.exit_code == 0
    assert "## Page 1" in output_path.read_text(encoding="utf-8")
    assert "## Page 2" in output_path.read_text(encoding="utf-8")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["page_count"] == 2


def test_cli_batch_processes_pdf_files(tmp_path: Path) -> None:
    input_dir = tmp_path / "documents"
    output_dir = tmp_path / "results"
    input_dir.mkdir()
    pdf_path = input_dir / "document.pdf"
    Image.new("RGB", (20, 10), color="white").save(pdf_path)

    result = runner.invoke(
        app,
        [
            "batch",
            str(input_dir),
            "--output-dir",
            str(output_dir),
            "--output-format",
            "json",
        ],
    )

    assert result.exit_code == 0
    assert (output_dir / "document.json").exists()


def test_cli_evaluate_outputs_comparison_json(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(app, ["evaluate", str(image_path)])

    assert result.exit_code == 0
    evaluation = json.loads(result.stdout)
    assert evaluation["input_path"] == str(image_path)
    assert evaluation["ocr_backend"] == "fake"
    assert [case["name"] for case in evaluation["cases"]] == [
        "original",
        "grayscale",
        "threshold_220",
        "threshold_220_deskew",
    ]
    assert evaluation["cases"][0]["text"] == "fake recognized text"


def test_cli_evaluate_writes_output_file(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    output_path = tmp_path / "evaluation.json"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(
        app,
        [
            "evaluate",
            str(image_path),
            "--threshold",
            "190",
            "--output",
            str(output_path),
        ],
    )

    assert result.exit_code == 0
    evaluation = json.loads(output_path.read_text(encoding="utf-8"))
    assert evaluation["cases"][2]["name"] == "threshold_190"
    assert evaluation["cases"][3]["deskew"] is True


def test_cli_evaluate_outputs_markdown(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(
        app,
        ["evaluate", str(image_path), "--output-format", "markdown"],
    )

    assert result.exit_code == 0
    assert "# OCR Evaluation" in result.stdout
    assert (
        "| Case | Preprocess | Threshold | Deskew | Confidence | Regions | "
        "Text Length |"
    ) in result.stdout
    assert "### original" in result.stdout
    assert "fake recognized text" in result.stdout


def test_cli_evaluate_writes_markdown_output_file(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    output_path = tmp_path / "evaluation.md"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(
        app,
        [
            "evaluate",
            str(image_path),
            "--output-format",
            "markdown",
            "--output",
            str(output_path),
        ],
    )

    assert result.exit_code == 0
    content = output_path.read_text(encoding="utf-8")
    assert "# OCR Evaluation" in content
    assert "threshold_220_deskew" in content


def test_cli_optimize_writes_best_text_and_json_report(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    output_path = tmp_path / "best.txt"
    report_path = tmp_path / "optimize.json"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(
        app,
        [
            "optimize",
            str(image_path),
            "--output",
            str(output_path),
            "--report",
            str(report_path),
        ],
    )

    assert result.exit_code == 0
    assert output_path.read_text(encoding="utf-8") == "fake recognized text"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["input_path"] == str(image_path)
    assert report["best_case"]["text"] == "fake recognized text"
    assert len(report["cases"]) == 7


def test_cli_optimize_writes_markdown_report(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    report_path = tmp_path / "optimize.md"
    Image.new("RGB", (10, 10), color="white").save(image_path)

    result = runner.invoke(
        app,
        [
            "optimize",
            str(image_path),
            "--report",
            str(report_path),
            "--output-format",
            "markdown",
        ],
    )

    assert result.exit_code == 0
    assert "fake recognized text" in result.stdout
    content = report_path.read_text(encoding="utf-8")
    assert "# OCR Optimization" in content
    assert "Best case: `original`" in content
