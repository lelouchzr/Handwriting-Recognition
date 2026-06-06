from handwriting.config import RecognitionConfig
from handwriting.models import (
    BoundingBox,
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
    RecognizedRegion,
)
from handwriting.recognizer import HandwritingRecognizer

__version__ = "0.6.1"

__all__ = [
    "HandwritingRecognizer",
    "BoundingBox",
    "RecognitionConfig",
    "DocumentRecognitionResult",
    "RecognitionResult",
    "RecognizedPage",
    "RecognizedRegion",
    "__version__",
]
