from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.models import DocumentRecognitionResult, RecognitionResult


def build_recognition_report(
    image_path: Path,
    config: RecognitionConfig,
    result: RecognitionResult | DocumentRecognitionResult,
) -> dict[str, object]:
    if isinstance(result, DocumentRecognitionResult):
        return {
            "input_path": str(image_path),
            "page_count": len(result.pages),
            "preprocess_mode": config.preprocess_mode,
            "deskew": config.deskew,
            "ocr_backend": config.ocr_backend,
            "confidence": result.confidence,
            "region_count": sum(len(page.result.regions) for page in result.pages),
            "text_length": len(result.text),
        }

    with Image.open(image_path) as image:
        image_size = [image.width, image.height]

    return {
        "input_path": str(image_path),
        "image_size": image_size,
        "page_count": 1,
        "preprocess_mode": config.preprocess_mode,
        "deskew": config.deskew,
        "ocr_backend": config.ocr_backend,
        "confidence": result.confidence,
        "region_count": len(result.regions),
        "text_length": len(result.text),
    }
