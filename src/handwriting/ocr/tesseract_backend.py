import pytesseract  # type: ignore[import-untyped]
from PIL import Image

from handwriting.models import RecognitionResult


class TesseractBackend:
    def recognize(self, image: Image.Image) -> RecognitionResult:
        text = pytesseract.image_to_string(image)

        return RecognitionResult(text=text.strip())