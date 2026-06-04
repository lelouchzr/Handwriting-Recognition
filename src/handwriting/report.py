from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.models import RecognitionResult


def build_recognition_report(
    image_path: Path,
    config: RecognitionConfig,
    result: RecognitionResult,
) -> dict[str, object]:
    with Image.open(image_path) as image:
        image_size = [image.width, image.height]

    return {
        "input_path": str(image_path),
        "image_size": image_size,
        "preprocess_mode": config.preprocess_mode,
        "deskew": config.deskew,
        "ocr_backend": config.ocr_backend,
        "confidence": result.confidence,
        "region_count": len(result.regions),
        "text_length": len(result.text),
    }
