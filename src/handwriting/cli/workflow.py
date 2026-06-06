import json
from pathlib import Path

import typer

from handwriting.config import RecognitionConfig
from handwriting.document.pdf import load_pdf_pages
from handwriting.exceptions import OCRError
from handwriting.models import (
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
)
from handwriting.recognizer import HandwritingRecognizer
from handwriting.report import build_recognition_report


def recognize_file_or_exit(
    path: Path,
    config: RecognitionConfig,
) -> RecognitionResult | DocumentRecognitionResult:
    recognizer = HandwritingRecognizer(config=config)
    try:
        if path.suffix.lower() == ".pdf":
            return recognize_pdf(path, recognizer)

        return recognizer.recognize(path)
    except OCRError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1) from exc


def recognize_pdf(
    pdf_path: Path,
    recognizer: HandwritingRecognizer,
) -> DocumentRecognitionResult:
    pages = []
    for page_number, page_image in enumerate(load_pdf_pages(pdf_path), start=1):
        page_result = recognizer.recognize_image(page_image)
        pages.append(RecognizedPage(page_number=page_number, result=page_result))

    text = "\n\n".join(page.result.text for page in pages if page.result.text)
    return DocumentRecognitionResult(
        text=text,
        confidence=average_page_confidence(pages),
        pages=pages,
    )


def average_page_confidence(pages: list[RecognizedPage]) -> float | None:
    confidences = [
        page.result.confidence
        for page in pages
        if page.result.confidence is not None
    ]
    if not confidences:
        return None

    return round(sum(confidences) / len(confidences), 2)


def write_report(
    report_path: Path,
    input_path: Path,
    config: RecognitionConfig,
    result: RecognitionResult | DocumentRecognitionResult,
) -> None:
    report_data = build_recognition_report(input_path, config, result)
    report_path.write_text(json.dumps(report_data, indent=2), encoding="utf-8")
