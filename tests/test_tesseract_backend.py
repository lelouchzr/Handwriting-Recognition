from unittest.mock import patch

from PIL import Image

from handwriting.ocr.tesseract_backend import TesseractBackend


def test_tesseract_backend_returns_stripped_text() -> None:
    backend = TesseractBackend()
    image = Image.new("RGB", (10, 10))

    with patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_string",
        return_value=" hello world \n",
    ):
        result = backend.recognize(image)

    assert result.text == "hello world"