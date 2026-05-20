from typing import Protocol

from PIL import Image

from handwriting.models import RecognitionResult


class OCRBackend(Protocol):
    def recognize(self, image: Image.Image) -> RecognitionResult:
        ...