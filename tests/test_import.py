from handwriting import (
    HandwritingRecognizer,
    RecognitionConfig,
    RecognitionResult,
    __version__,
)


def test_package_imports_public_api() -> None:
    assert __version__ == "0.1.0"
    assert RecognitionConfig is not None
    assert HandwritingRecognizer is not None
    assert RecognitionResult is not None