from handwriting.config import RecognitionConfig
from handwriting.presets import apply_preset


def test_printed_preset_uses_threshold_and_single_block_psm() -> None:
    config = apply_preset(RecognitionConfig(), "printed")

    assert config.preprocess_mode == "threshold"
    assert config.threshold == 220
    assert config.tesseract_psm == 6


def test_handwritten_preset_disables_preprocessing_and_uses_sparse_text_psm() -> None:
    config = apply_preset(RecognitionConfig(), "handwritten")

    assert config.preprocess_mode == "none"
    assert config.tesseract_psm == 11


def test_noisy_preset_uses_threshold_and_deskew() -> None:
    config = apply_preset(RecognitionConfig(), "noisy")

    assert config.preprocess_mode == "threshold"
    assert config.threshold == 180
    assert config.deskew is True
    assert config.tesseract_psm == 6
