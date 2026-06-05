from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.image.loader import load_image
from handwriting.image.preprocessing import (
    convert_to_grayscale,
    deskew_image,
    preprocess_image,
)
from handwriting.image.segmentation import detect_text_regions
from handwriting.image.visualization import draw_bounding_boxes
from handwriting.models import BoundingBox, RecognitionResult, RecognizedRegion
from handwriting.ocr.base import OCRBackend
from handwriting.ocr.fake_backend import FakeOCRBackend
from handwriting.ocr.tesseract_backend import TesseractBackend


class HandwritingRecognizer:
    def __init__(
        self,
        config: RecognitionConfig | None = None,
        ocr_backend: OCRBackend | None = None,
    ) -> None:
        self.config = config or RecognitionConfig()
        self.ocr_backend = ocr_backend or _create_ocr_backend(self.config)

    def recognize(self, path: str | Path) -> RecognitionResult:
        image = load_image(path)
        return self.recognize_image(image)

    def recognize_image(self, image: Image.Image) -> RecognitionResult:
        if self.config.preprocess_mode == "none":
            pass
        elif self.config.preprocess_mode == "grayscale":
            image = convert_to_grayscale(image)
        elif self.config.preprocess_mode == "threshold":
            image = preprocess_image(image, threshold=self.config.threshold)
        else:
            raise ValueError(
                f"Unsupported preprocess mode: {self.config.preprocess_mode}"
            )

        if self.config.deskew:
            image = deskew_image(image)

        if self.config.debug_image_path is not None:
            image.save(self.config.debug_image_path)

        boxes = None
        if self.config.segment_regions or self.config.debug_regions_path is not None:
            boxes = self._detect_regions(image)

        if self.config.debug_regions_path is not None:
            annotated = draw_bounding_boxes(image, boxes or [])
            annotated.save(self.config.debug_regions_path)

        if self.config.segment_regions:
            return self._recognize_regions(image, boxes or [])

        return self.ocr_backend.recognize(image)

    def _detect_regions(self, image: Image.Image) -> list[BoundingBox]:
        return detect_text_regions(
            image,
            min_area=self.config.min_region_area,
            min_width=self.config.min_region_width,
            min_height=self.config.min_region_height,
        )

    def _recognize_regions(
        self,
        image: Image.Image,
        boxes: list[BoundingBox],
    ) -> RecognitionResult:
        if not boxes:
            return self.ocr_backend.recognize(image)

        regions = []
        for box in boxes:
            crop = _crop_region(image, box, padding=self.config.region_padding)
            result = self.ocr_backend.recognize(crop)
            if not result.text:
                continue

            regions.append(
                RecognizedRegion(
                    text=result.text,
                    bounding_box=box,
                    confidence=result.confidence,
                )
            )

        text = "\n".join(region.text for region in regions if region.text)
        return RecognitionResult(
            text=text,
            confidence=_average_region_confidence(regions),
            regions=regions,
        )


def _crop_region(
    image: Image.Image,
    box: BoundingBox,
    padding: int = 0,
) -> Image.Image:
    left = max(box.x - padding, 0)
    top = max(box.y - padding, 0)
    right = min(box.x + box.width + padding, image.width)
    bottom = min(box.y + box.height + padding, image.height)

    return image.crop((left, top, right, bottom))


def _average_region_confidence(regions: list[RecognizedRegion]) -> float | None:
    confidences = [
        region.confidence
        for region in regions
        if region.confidence is not None
    ]
    if not confidences:
        return None

    return round(sum(confidences) / len(confidences), 2)


def _create_ocr_backend(config: RecognitionConfig) -> OCRBackend:
    if config.ocr_backend == "fake":
        return FakeOCRBackend()

    if config.ocr_backend == "tesseract":
        return TesseractBackend(
            language=config.tesseract_language,
            page_segmentation_mode=config.tesseract_psm,
        )

    raise ValueError(f"Unsupported OCR backend: {config.ocr_backend}")
