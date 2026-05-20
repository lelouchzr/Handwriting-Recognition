from PIL import Image

from handwriting.models import RecognitionResult


class FakeOCRBackend:
    def __init__(self, text: str = "fake recognized text") -> None:
        self.text = text

    def recognize(self, image: Image.Image) -> RecognitionResult:
        return RecognitionResult(text=self.text)