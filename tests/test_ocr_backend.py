from PIL import Image

from handwriting.models import RecognitionResult
from handwriting.ocr.base import OCRBackend


class FakeOCRBackend:
    def recognize(self, image: Image.Image) -> RecognitionResult:
        return RecognitionResult(text="hello")


def test_fake_ocr_backend_matches_protocol() -> None:
    backend: OCRBackend = FakeOCRBackend()
    image = Image.new("RGB", (10, 10))

    result = backend.recognize(image)

    assert result.text == "hello"