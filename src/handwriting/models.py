from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    x: int
    y: int
    width: int
    height: int


class RecognizedRegion(BaseModel):
    text: str
    bounding_box: BoundingBox


class RecognitionResult(BaseModel):
    text: str
    regions: list[RecognizedRegion] = Field(default_factory=list)
