from pydantic import BaseModel


class RecognitionResult(BaseModel):
    text: str