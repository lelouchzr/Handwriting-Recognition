from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.models import (
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
)
from handwriting.report import build_recognition_report


def test_build_recognition_report_returns_workflow_metadata(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (20, 10), color="white").save(image_path)
    config = RecognitionConfig(ocr_backend="fake", deskew=True)
    result = RecognitionResult(text="hello", confidence=90.0)

    report = build_recognition_report(image_path, config, result)

    assert report == {
        "input_path": str(image_path),
        "image_size": [20, 10],
        "page_count": 1,
        "preprocess_mode": "threshold",
        "deskew": True,
        "ocr_backend": "fake",
        "confidence": 90.0,
        "region_count": 0,
        "text_length": 5,
    }


def test_build_recognition_report_returns_document_metadata(tmp_path: Path) -> None:
    pdf_path = tmp_path / "document.pdf"
    config = RecognitionConfig(ocr_backend="fake", deskew=True)
    result = DocumentRecognitionResult(
        text="page one\n\npage two",
        confidence=85.0,
        pages=[
            RecognizedPage(
                page_number=1,
                result=RecognitionResult(text="page one", confidence=80.0),
            ),
            RecognizedPage(
                page_number=2,
                result=RecognitionResult(text="page two", confidence=90.0),
            ),
        ],
    )

    report = build_recognition_report(pdf_path, config, result)

    assert report == {
        "input_path": str(pdf_path),
        "page_count": 2,
        "preprocess_mode": "threshold",
        "deskew": True,
        "ocr_backend": "fake",
        "confidence": 85.0,
        "region_count": 0,
        "text_length": len("page one\n\npage two"),
    }
