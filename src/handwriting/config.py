from typing import Literal

from pydantic import BaseModel, Field


class RecognitionConfig(BaseModel):
    threshold: int = Field(default=128, ge=0, le=255)
    ocr_backend: Literal["fake", "tesseract"] = "fake"
    preprocess: bool = True