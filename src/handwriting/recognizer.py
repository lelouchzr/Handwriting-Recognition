from pathlib import Path

from handwriting.config import RecognitionConfig
from handwriting.image.loader import load_image
from handwriting.image.preprocessing import preprocess_image
from handwriting.models import RecognitionResult
from handwriting.ocr.base import OCRBackend
from handwriting.ocr.fake_backend import FakeOCRBackend


class HandwritingRecognizer:
    def __init__(
        self,
        config: RecognitionConfig | None = None,
        ocr_backend: OCRBackend | None = None,
    ) -> None:
        self.config = config or RecognitionConfig()
        self.ocr_backend = ocr_backend or FakeOCRBackend()

    def recognize(self, path: str | Path) -> RecognitionResult:
        image = load_image(path)
        preprocessed_image = preprocess_image(image, threshold=self.config.threshold)

        return self.ocr_backend.recognize(preprocessed_image)