from unittest.mock import patch

import pytesseract  # type: ignore[import-untyped]
import pytest
from PIL import Image

from handwriting.exceptions import OCRError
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


def test_tesseract_backend_raises_clear_error_when_tesseract_is_missing() -> None:
    backend = TesseractBackend()
    image = Image.new("RGB", (10, 10))

    with patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_string",
        side_effect=pytesseract.TesseractNotFoundError(),
    ):
        with pytest.raises(OCRError, match="Tesseract is not installed"):
            backend.recognize(image)