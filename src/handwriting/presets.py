from typing import Literal

from handwriting.config import RecognitionConfig

PresetName = Literal["none", "printed", "handwritten", "noisy"]


def apply_preset(config: RecognitionConfig, preset: PresetName) -> RecognitionConfig:
    if preset == "none":
        return config

    if preset == "printed":
        return config.model_copy(
            update={
                "preprocess_mode": "threshold",
                "threshold": 220,
                "tesseract_psm": 6,
            }
        )

    if preset == "handwritten":
        return config.model_copy(
            update={
                "preprocess_mode": "none",
                "tesseract_psm": 11,
            }
        )

    if preset == "noisy":
        return config.model_copy(
            update={
                "preprocess_mode": "threshold",
                "threshold": 180,
                "deskew": True,
                "tesseract_psm": 6,
            }
        )

    raise ValueError(f"Unsupported preset: {preset}")
