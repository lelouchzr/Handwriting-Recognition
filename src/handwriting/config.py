from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class RecognitionConfig(BaseModel):
    threshold: int = Field(default=128, ge=0, le=255)
    ocr_backend: Literal["fake", "tesseract"] = "fake"
    debug_image_path: Path | None = None
    debug_regions_path: Path | None = None
    preprocess_mode: Literal["none", "grayscale", "threshold"] = "threshold"
    deskew: bool = False
    segment_regions: bool = False
    min_region_area: int = Field(default=25, ge=0)
    min_region_width: int = Field(default=1, ge=0)
    min_region_height: int = Field(default=1, ge=0)
    region_padding: int = Field(default=0, ge=0)
    tesseract_language: str = Field(default="eng", min_length=1)
    tesseract_psm: int | None = Field(default=None, ge=0, le=13)
