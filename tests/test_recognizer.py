from pathlib import Path

from PIL import Image

from handwriting.recognizer import HandwritingRecognizer


def test_recognizer_returns_ocr_result(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (10, 10), color="white")
    image.save(image_path)

    recognizer = HandwritingRecognizer()

    result = recognizer.recognize(image_path)

    assert result.text == "fake recognized text"