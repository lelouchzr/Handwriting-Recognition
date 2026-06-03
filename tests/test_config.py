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


def test_recognition_config_has_default_preprocess_mode() -> None:
    config = RecognitionConfig()

    assert config.preprocess_mode == "threshold"


def test_recognition_config_rejects_unknown_preprocess_mode() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig.model_validate({"preprocess_mode": "unknown"})


def test_recognition_config_disables_deskew_by_default() -> None:
    config = RecognitionConfig()

    assert config.deskew is False


def test_recognition_config_disables_region_segmentation_by_default() -> None:
    config = RecognitionConfig()

    assert config.segment_regions is False


def test_recognition_config_has_no_debug_regions_path_by_default() -> None:
    config = RecognitionConfig()

    assert config.debug_regions_path is None


def test_recognition_config_rejects_negative_min_region_area() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(min_region_area=-1)


def test_recognition_config_has_default_region_padding() -> None:
    config = RecognitionConfig()

    assert config.region_padding == 0


def test_recognition_config_rejects_negative_region_padding() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(region_padding=-1)


def test_recognition_config_has_default_tesseract_options() -> None:
    config = RecognitionConfig()

    assert config.tesseract_language == "eng"
    assert config.tesseract_psm is None


def test_recognition_config_rejects_empty_tesseract_language() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(tesseract_language="")


def test_recognition_config_rejects_invalid_tesseract_psm() -> None:
    with pytest.raises(ValidationError):
        RecognitionConfig(tesseract_psm=14)
