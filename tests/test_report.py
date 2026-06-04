from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.models import RecognitionResult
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
        "preprocess_mode": "threshold",
        "deskew": True,
        "ocr_backend": "fake",
        "confidence": 90.0,
        "region_count": 0,
        "text_length": 5,
    }
