import pytest
from pydantic import ValidationError

from handwriting.config import RecognitionConfig


def test_recognition_config_has_default_threshold() -> None:
    config = RecognitionConfig()

    assert config.threshold == 128


def test_recognition_config_rejects_invalid_threshold() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(threshold=256)


def test_recognition_config_has_default_ocr_backend() -> None:
    config = RecognitionConfig()

    assert config.ocr_backend == "fake"


def test_recognition_config_rejects_unknown_ocr_backend() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig.model_validate({"ocr_backend": "unknown"})


def test_recognition_config_has_default_preprocess() -> None:
    config = RecognitionConfig()

    assert config.preprocess is True


def test_recognition_config_has_default_preprocess_mode() -> None:
    config = RecognitionConfig()

    assert config.preprocess_mode == "threshold"


def test_recognition_config_rejects_unknown_preprocess_mode() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig.model_validate({"preprocess_mode": "unknown"})