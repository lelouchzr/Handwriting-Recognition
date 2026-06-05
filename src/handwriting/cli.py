import json
from pathlib import Path
from typing import Annotated, Literal

import typer

from handwriting.config import RecognitionConfig
from handwriting.document.pdf import load_pdf_pages
from handwriting.exceptions import OCRError
from handwriting.models import (
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
)
from handwriting.output.json import result_to_json
from handwriting.output.markdown import result_to_markdown
from handwriting.presets import PresetName, apply_preset
from handwriting.recognizer import HandwritingRecognizer
from handwriting.report import build_recognition_report

app = typer.Typer()
SUPPORTED_IMAGE_EXTENSIONS: set[str] = {".jpg", ".jpeg", ".png"}
SUPPORTED_DOCUMENT_EXTENSIONS: set[str] = SUPPORTED_IMAGE_EXTENSIONS | {".pdf"}


@app.command()
def main(
    args: Annotated[list[str], typer.Argument()],
    output: Path | None = None,
    output_dir: Path | None = None,
    threshold: int | None = None,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    debug_image: Path | None = None,
    debug_regions: Path | None = None,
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
    if args[0] == "batch":
        if len(args) != 2:
            typer.echo("Error: batch requires an input directory", err=True)
            raise typer.Exit(code=1)
        if output_dir is None:
            typer.echo("Error: batch requires --output-dir", err=True)
            raise typer.Exit(code=1)

        _run_batch(
            input_dir=Path(args[1]),
            output_dir=output_dir,
            threshold=threshold,
            ocr_backend=ocr_backend,
            preprocess_mode=preprocess_mode,
            deskew=deskew,
            output_format=output_format,
            segment_regions=segment_regions,
            min_region_area=min_region_area,
            min_region_width=min_region_width,
            min_region_height=min_region_height,
            region_padding=region_padding,
            tesseract_language=tesseract_language,
            tesseract_psm=tesseract_psm,
            preset=preset,
            report=report,
        )
        return

    if len(args) != 1:
        typer.echo("Error: expected one image path", err=True)
        raise typer.Exit(code=1)

    image_path = Path(args[0])

    config = _build_config(
        threshold=threshold,
        ocr_backend=ocr_backend,
        debug_image_path=debug_image,
        debug_regions_path=debug_regions,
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

    result = _recognize_or_exit(image_path, config)
    content = _format_result(result, output_format)

    if output is None:
        typer.echo(content)
    else:
        output.write_text(content, encoding="utf-8")

    if report is not None:
        _write_report(report, image_path, config, result)


def _run_batch(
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

    config = _build_config(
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

    output_dir.mkdir(parents=True, exist_ok=True)
    reports = []
    for image_path in _iter_image_paths(input_dir):
        result = _recognize_or_exit(image_path, config)
        output_path = output_dir / (
            f"{image_path.stem}.{_output_extension(output_format)}"
        )
        output_path.write_text(_format_result(result, output_format), encoding="utf-8")
        reports.append(build_recognition_report(image_path, config, result))

    if report is not None:
        report.write_text(json.dumps(reports, indent=2), encoding="utf-8")

    typer.echo(f"Processed {len(reports)} file(s)")


def _build_config(
    threshold: int | None,
    ocr_backend: Literal["fake", "tesseract"],
    debug_image_path: Path | None,
    debug_regions_path: Path | None,
    preprocess_mode: Literal["none", "grayscale", "threshold"] | None,
    deskew: bool | None,
    segment_regions: bool,
    min_region_area: int,
    min_region_width: int,
    min_region_height: int,
    region_padding: int,
    tesseract_language: str,
    tesseract_psm: int | None,
    preset: PresetName,
) -> RecognitionConfig:
    config = RecognitionConfig(
        ocr_backend=ocr_backend,
        debug_image_path=debug_image_path,
        debug_regions_path=debug_regions_path,
        segment_regions=segment_regions,
        min_region_area=min_region_area,
        min_region_width=min_region_width,
        min_region_height=min_region_height,
        region_padding=region_padding,
        tesseract_language=tesseract_language,
        tesseract_psm=tesseract_psm,
    )
    config = apply_preset(config, preset)

    updates: dict[str, object] = {}
    if threshold is not None:
        updates["threshold"] = threshold
    if preprocess_mode is not None:
        updates["preprocess_mode"] = preprocess_mode
    if deskew is not None:
        updates["deskew"] = deskew

    if not updates:
        return config

    return config.model_copy(update=updates)


def _recognize_or_exit(
    image_path: Path,
    config: RecognitionConfig,
) -> RecognitionResult | DocumentRecognitionResult:
    recognizer = HandwritingRecognizer(config=config)
    try:
        if image_path.suffix.lower() == ".pdf":
            return _recognize_pdf(image_path, config, recognizer)

        return recognizer.recognize(image_path)
    except OCRError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1) from exc


def _recognize_pdf(
    pdf_path: Path,
    config: RecognitionConfig,
    recognizer: HandwritingRecognizer,
) -> DocumentRecognitionResult:
    pages = []
    for page_number, page_image in enumerate(load_pdf_pages(pdf_path), start=1):
        page_result = recognizer.recognize_image(page_image)
        pages.append(RecognizedPage(page_number=page_number, result=page_result))

    text = "\n\n".join(page.result.text for page in pages if page.result.text)
    return DocumentRecognitionResult(
        text=text,
        confidence=_average_page_confidence(pages),
        pages=pages,
    )


def _average_page_confidence(pages: list[RecognizedPage]) -> float | None:
    confidences = [
        page.result.confidence
        for page in pages
        if page.result.confidence is not None
    ]
    if not confidences:
        return None

    return round(sum(confidences) / len(confidences), 2)


def _format_result(
    result: RecognitionResult | DocumentRecognitionResult,
    output_format: Literal["text", "json", "markdown"],
) -> str:
    if output_format == "json":
        return result_to_json(result)
    if output_format == "markdown":
        return result_to_markdown(result)

    return result.text


def _write_report(
    report_path: Path,
    image_path: Path,
    config: RecognitionConfig,
    result: RecognitionResult | DocumentRecognitionResult,
) -> None:
    report_data = build_recognition_report(image_path, config, result)
    report_path.write_text(json.dumps(report_data, indent=2), encoding="utf-8")


def _iter_image_paths(input_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in input_dir.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_DOCUMENT_EXTENSIONS
    )


def _output_extension(output_format: Literal["text", "json", "markdown"]) -> str:
    if output_format == "json":
        return "json"
    if output_format == "markdown":
        return "md"

    return "txt"


if __name__ == "__main__":
    app()
