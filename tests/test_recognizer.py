from pathlib import Path

from PIL import Image, ImageDraw

from handwriting.config import RecognitionConfig
from handwriting.models import RecognitionResult
from handwriting.ocr.tesseract_backend import TesseractBackend
from handwriting.recognizer import HandwritingRecognizer


class CapturingOCRBackend:
    def __init__(self) -> None:
        self.image_mode: str | None = None
        self.image_size: tuple[int, int] | None = None
        self.call_count = 0

    def recognize(self, image: Image.Image) -> RecognitionResult:
        self.image_mode = image.mode
        self.image_size = image.size
        self.call_count += 1
        return RecognitionResult(text="captured")


class EmptyOCRBackend:
    def recognize(self, image: Image.Image) -> RecognitionResult:
        return RecognitionResult(text="")


class ConfidenceOCRBackend:
    def __init__(self) -> None:
        self.call_count = 0

    def recognize(self, image: Image.Image) -> RecognitionResult:
        self.call_count += 1
        return RecognitionResult(
            text=f"region {self.call_count}",
            confidence=80.0 + self.call_count,
        )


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


def test_recognizer_can_deskew_before_ocr(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (80, 40), color="white")
    image.save(image_path)

    backend = CapturingOCRBackend()
    config = RecognitionConfig(preprocess_mode="none", deskew=True)
    recognizer = HandwritingRecognizer(config=config, ocr_backend=backend)

    result = recognizer.recognize(image_path)

    assert result.text == "captured"
    assert backend.image_mode == "RGB"
    assert backend.image_size == (80, 40)


def test_recognizer_can_save_debug_regions_image(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    debug_regions_path = tmp_path / "regions.png"
    image = Image.new("RGB", (80, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 40, 25), fill="black")
    image.save(image_path)

    config = RecognitionConfig(
        debug_regions_path=debug_regions_path,
        preprocess_mode="none",
    )
    recognizer = HandwritingRecognizer(config=config)

    recognizer.recognize(image_path)

    assert debug_regions_path.exists()


def test_recognizer_can_run_ocr_per_detected_region(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (120, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 40, 25), fill="black")
    draw.rectangle((10, 45, 40, 60), fill="black")
    image.save(image_path)

    backend = CapturingOCRBackend()
    config = RecognitionConfig(
        preprocess_mode="none",
        segment_regions=True,
        min_region_area=50,
    )
    recognizer = HandwritingRecognizer(config=config, ocr_backend=backend)

    result = recognizer.recognize(image_path)

    assert backend.call_count == 2
    assert result.text == "captured\ncaptured"
    assert len(result.regions) == 2


def test_recognizer_skips_empty_region_text(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (80, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 40, 25), fill="black")
    image.save(image_path)

    config = RecognitionConfig(
        preprocess_mode="none",
        segment_regions=True,
        min_region_area=50,
    )
    recognizer = HandwritingRecognizer(config=config, ocr_backend=EmptyOCRBackend())

    result = recognizer.recognize(image_path)

    assert result.text == ""
    assert result.regions == []


def test_recognizer_adds_padding_to_region_crop(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (80, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((20, 20, 30, 30), fill="black")
    image.save(image_path)

    backend = CapturingOCRBackend()
    config = RecognitionConfig(
        preprocess_mode="none",
        segment_regions=True,
        min_region_area=50,
        region_padding=5,
    )
    recognizer = HandwritingRecognizer(config=config, ocr_backend=backend)

    recognizer.recognize(image_path)

    assert backend.image_size is not None
    assert backend.image_size[0] > 11
    assert backend.image_size[1] > 11


def test_recognizer_preserves_region_confidence(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    image = Image.new("RGB", (120, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 40, 25), fill="black")
    draw.rectangle((10, 45, 40, 60), fill="black")
    image.save(image_path)

    config = RecognitionConfig(
        preprocess_mode="none",
        segment_regions=True,
        min_region_area=50,
    )
    recognizer = HandwritingRecognizer(
        config=config,
        ocr_backend=ConfidenceOCRBackend(),
    )

    result = recognizer.recognize(image_path)

    assert result.confidence == 81.5
    assert [region.confidence for region in result.regions] == [81.0, 82.0]


def test_recognizer_creates_tesseract_backend_with_tuning_options() -> None:
    config = RecognitionConfig(
        ocr_backend="tesseract",
        tesseract_language="fra",
        tesseract_psm=6,
    )

    recognizer = HandwritingRecognizer(config=config)

    assert isinstance(recognizer.ocr_backend, TesseractBackend)
    assert recognizer.ocr_backend.language == "fra"
    assert recognizer.ocr_backend.page_segmentation_mode == 6
