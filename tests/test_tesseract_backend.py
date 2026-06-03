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
    ), patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_data",
        return_value={"conf": ["-1", "80", "90"]},
    ):
        result = backend.recognize(image)

    assert result.text == "hello world"
    assert result.confidence == 85.0


def test_tesseract_backend_passes_language_and_psm_to_tesseract() -> None:
    backend = TesseractBackend(language="fra", page_segmentation_mode=6)
    image = Image.new("RGB", (10, 10))

    with patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_string",
        return_value="bonjour",
    ) as image_to_string, patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_data",
        return_value={"conf": ["80"]},
    ) as image_to_data:
        backend.recognize(image)

    image_to_string.assert_called_once_with(
        image,
        lang="fra",
        config="--psm 6",
    )
    image_to_data.assert_called_once()
    assert image_to_data.call_args.kwargs["lang"] == "fra"
    assert image_to_data.call_args.kwargs["config"] == "--psm 6"


def test_tesseract_backend_raises_clear_error_when_tesseract_is_missing() -> None:
    backend = TesseractBackend()
    image = Image.new("RGB", (10, 10))

    with patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_string",
        side_effect=pytesseract.TesseractNotFoundError(),
    ):
        with pytest.raises(OCRError, match="Tesseract is not installed"):
            backend.recognize(image)


def test_tesseract_backend_returns_none_confidence_when_no_valid_confidence() -> None:
    backend = TesseractBackend()
    image = Image.new("RGB", (10, 10))

    with patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_string",
        return_value="hello",
    ), patch(
        "handwriting.ocr.tesseract_backend.pytesseract.image_to_data",
        return_value={"conf": ["-1"]},
    ):
        result = backend.recognize(image)

    assert result.confidence is None
