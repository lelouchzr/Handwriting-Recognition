import pytest
from pydantic import ValidationError

from handwriting.config import RecognitionConfig


def test_recognition_config_has_default_threshold() -> None:
    config = RecognitionConfig()

    assert config.threshold == 128


def test_recognition_config_rejects_invalid_threshold() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(threshold=256)