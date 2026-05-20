from handwriting.config import RecognitionConfig
from handwriting.models import RecognitionResult
from handwriting.recognizer import HandwritingRecognizer

__version__ = "0.1.0"

__all__ = [
    "HandwritingRecognizer",
    "RecognitionConfig",
    "RecognitionResult",
    "__version__",
]