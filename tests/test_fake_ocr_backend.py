from PIL import Image

from handwriting.ocr.fake_backend import FakeOCRBackend


def test_fake_ocr_backend_returns_configured_text() -> None:
    backend = FakeOCRBackend(text="hello from fake backend")
    image = Image.new("RGB", (10, 10))

    result = backend.recognize(image)

    assert result.text == "hello from fake backend"