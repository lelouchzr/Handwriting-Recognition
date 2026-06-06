import json
from pathlib import Path
from typing import Literal

import typer

from handwriting.cli.config import build_config
from handwriting.cli.formatting import format_result, output_extension
from handwriting.cli.workflow import recognize_file_or_exit
from handwriting.config import RecognitionConfig
from handwriting.presets import PresetName
from handwriting.report import build_recognition_report

SUPPORTED_IMAGE_EXTENSIONS: set[str] = {".jpg", ".jpeg", ".png"}
SUPPORTED_DOCUMENT_EXTENSIONS: set[str] = SUPPORTED_IMAGE_EXTENSIONS | {".pdf"}


def run_batch(
    input_dir: Path,
    output_dir: Path,
    threshold: int | None = None,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    preprocess_mode: Literal["none", "grayscale", "threshold"] | None = None,
    deskew: bool | None = None,
    output_format: Literal["text", "json", "markdown"] = "text",
    segment_regions: bool = False,
    min_region_area: int = 25,
    min_region_width: int = 1,
    min_region_height: int = 1,
    region_padding: int = 0,
    tesseract_language: str = "eng",
    tesseract_psm: int | None = None,
    preset: PresetName = "none",
    report: Path | None = None,
) -> None:
    if not input_dir.is_dir():
        typer.echo(f"Error: input directory does not exist: {input_dir}", err=True)
        raise typer.Exit(code=1)

    config = build_config(
        threshold=threshold,
        ocr_backend=ocr_backend,
        debug_image_path=None,
        debug_regions_path=None,
        preprocess_mode=preprocess_mode,
        deskew=deskew,
        segment_regions=segment_regions,
        min_region_area=min_region_area,
        min_region_width=min_region_width,
        min_region_height=min_region_height,
        region_padding=region_padding,
        tesseract_language=tesseract_language,
        tesseract_psm=tesseract_psm,
        preset=preset,
    )

    process_batch(input_dir, output_dir, output_format, config, report)


def process_batch(
    input_dir: Path,
    output_dir: Path,
    output_format: Literal["text", "json", "markdown"],
    config: RecognitionConfig,
    report: Path | None = None,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    reports = []
    for input_path in iter_supported_paths(input_dir):
        result = recognize_file_or_exit(input_path, config)
        output_path = output_dir / (
            f"{input_path.stem}.{output_extension(output_format)}"
        )
        output_path.write_text(format_result(result, output_format), encoding="utf-8")
        reports.append(build_recognition_report(input_path, config, result))

    if report is not None:
        report.write_text(json.dumps(reports, indent=2), encoding="utf-8")

    typer.echo(f"Processed {len(reports)} file(s)")


def iter_supported_paths(input_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in input_dir.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_DOCUMENT_EXTENSIONS
    )
