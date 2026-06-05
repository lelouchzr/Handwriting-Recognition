from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    x: int
    y: int
    width: int
    height: int


class RecognizedRegion(BaseModel):
    text: str
    bounding_box: BoundingBox
    confidence: float | None = Field(default=None, ge=0, le=100)


class RecognitionResult(BaseModel):
    text: str
    confidence: float | None = Field(default=None, ge=0, le=100)
    regions: list[RecognizedRegion] = Field(default_factory=list)


class RecognizedPage(BaseModel):
    page_number: int = Field(ge=1)
    result: RecognitionResult


class DocumentRecognitionResult(BaseModel):
    text: str
    confidence: float | None = Field(default=None, ge=0, le=100)
    pages: list[RecognizedPage] = Field(default_factory=list)
