import pytesseract  # type: ignore[import-untyped]
from PIL import Image

from handwriting.exceptions import OCRError
from handwriting.models import RecognitionResult


class TesseractBackend:
    def recognize(self, image: Image.Image) -> RecognitionResult:
        try:
            text = pytesseract.image_to_string(image)
        except pytesseract.TesseractNotFoundError as exc:
            raise OCRError(
                "Tesseract is not installed or is not available on PATH. "
                "Install it with: brew install tesseract"
            ) from exc

        return RecognitionResult(text=text.strip())