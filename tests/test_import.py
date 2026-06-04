from handwriting import (
    BoundingBox,
    HandwritingRecognizer,
    RecognitionConfig,
    RecognitionResult,
    RecognizedRegion,
    __version__,
)


def test_package_imports_public_api() -> None:
    assert __version__ == "0.5.0"
    assert RecognitionConfig is not None
    assert BoundingBox is not None
    assert HandwritingRecognizer is not None
    assert RecognitionResult is not None
    assert RecognizedRegion is not None
