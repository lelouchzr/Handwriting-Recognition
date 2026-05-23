from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.models import RecognitionResult
from handwriting.recognizer import HandwritingRecognizer


class CapturingOCRBackend:
    def __init__(self) -> None:
        self.image_mode: str | None = None

    def recognize(self, image: Image.Image) -> RecognitionResult:
        self.image_mode = image.mode
        return RecognitionResult(text="captured")


def test_recognizer_returns_ocr_result(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    recognizer = HandwritingRecognizer()

    result = recognizer.recognize(image_path)

    assert result.text == "fake recognized text"


def test_recognizer_can_use_fake_backend_from_config(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    config = RecognitionConfig(ocr_backend="fake")
    recognizer = HandwritingRecognizer(config=config)

    result = recognizer.recognize(image_path)

    assert result.text == "fake recognized text"


def test_recognizer_can_skip_preprocessing(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    backend = CapturingOCRBackend()
    config = RecognitionConfig(preprocess_mode="none")
    recognizer = HandwritingRecognizer(config=config, ocr_backend=backend)

    result = recognizer.recognize(image_path)

    assert result.text == "captured"
    assert backend.image_mode == "RGB"


def test_recognizer_can_save_debug_image(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    debug_path = tmp_path / "debug.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    config = RecognitionConfig(debug_image_path=debug_path)
    recognizer = HandwritingRecognizer(config=config)

    recognizer.recognize(image_path)

    assert debug_path.exists()