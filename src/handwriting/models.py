from pydantic import BaseModel


class RecognitionResult(BaseModel):
    text: str


class BoundingBox(BaseModel):
    x: int
    y: int
    width: int
    height: int