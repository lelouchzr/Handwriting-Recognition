from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.image.loader import load_image
from handwriting.image.preprocessing import convert_to_grayscale, preprocess_image
from handwriting.image.segmentation import detect_text_regions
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

        if self.config.debug_image_path is not None:
            image.save(self.config.debug_image_path)

        if self.config.segment_regions:
            return self._recognize_regions(image)

        return self.ocr_backend.recognize(image)

    def _recognize_regions(self, image: Image.Image) -> RecognitionResult:
        boxes = detect_text_regions(
            image,
            min_area=self.config.min_region_area,
            min_width=self.config.min_region_width,
            min_height=self.config.min_region_height,
        )

        if not boxes:
            return self.ocr_backend.recognize(image)

        regions = []
        for box in boxes:
            crop = _crop_region(image, box)
            result = self.ocr_backend.recognize(crop)
            regions.append(
                RecognizedRegion(text=result.text, bounding_box=box)
            )

        text = "\n".join(region.text for region in regions if region.text)
        return RecognitionResult(text=text, regions=regions)


def _crop_region(image: Image.Image, box: BoundingBox) -> Image.Image:
    return image.crop((box.x, box.y, box.x + box.width, box.y + box.height))


def _create_ocr_backend(config: RecognitionConfig) -> OCRBackend:
    if config.ocr_backend == "fake":
        return FakeOCRBackend()

    if config.ocr_backend == "tesseract":
        return TesseractBackend()

    raise ValueError(f"Unsupported OCR backend: {config.ocr_backend}")
