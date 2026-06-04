from handwriting.config import RecognitionConfig
from handwriting.models import BoundingBox, RecognitionResult, RecognizedRegion
from handwriting.recognizer import HandwritingRecognizer

__version__ = "0.5.0"

__all__ = [
    "HandwritingRecognizer",
    "BoundingBox",
    "RecognitionConfig",
    "RecognitionResult",
    "RecognizedRegion",
    "__version__",
]
