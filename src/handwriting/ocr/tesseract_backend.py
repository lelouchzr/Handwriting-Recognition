import pytesseract  # type: ignore[import-untyped]
from PIL import Image
from pytesseract import Output

from handwriting.exceptions import OCRError
from handwriting.models import RecognitionResult


class TesseractBackend:
    def __init__(
        self,
        language: str = "eng",
        page_segmentation_mode: int | None = None,
    ) -> None:
        self.language = language
        self.page_segmentation_mode = page_segmentation_mode

    def recognize(self, image: Image.Image) -> RecognitionResult:
        config = _build_tesseract_config(self.page_segmentation_mode)

        try:
            text = pytesseract.image_to_string(
                image,
                lang=self.language,
                config=config,
            )
            ocr_data = pytesseract.image_to_data(
                image,
                lang=self.language,
                config=config,
                output_type=Output.DICT,
            )
        except pytesseract.TesseractNotFoundError as exc:
            raise OCRError(
                "Tesseract is not installed or is not available on PATH. "
                "Install it with: brew install tesseract"
            ) from exc

        return RecognitionResult(
            text=text.strip(),
            confidence=_average_confidence(ocr_data.get("conf", [])),
        )


def _build_tesseract_config(page_segmentation_mode: int | None) -> str:
    if page_segmentation_mode is None:
        return ""

    return f"--psm {page_segmentation_mode}"


def _average_confidence(values: list[str | int | float]) -> float | None:
    confidences = []
    for value in values:
        try:
            confidence = float(value)
        except ValueError:
            continue

        if confidence >= 0:
            confidences.append(confidence)

    if not confidences:
        return None

    return round(sum(confidences) / len(confidences), 2)
