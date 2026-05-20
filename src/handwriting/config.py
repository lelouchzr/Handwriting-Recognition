from pydantic import BaseModel, Field


class RecognitionConfig(BaseModel):
    threshold: int = Field(default=128, ge=0, le=255)