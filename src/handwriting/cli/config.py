from pathlib import Path
from typing import Literal

from handwriting.config import RecognitionConfig
from handwriting.presets import PresetName, apply_preset


def build_config(
    threshold: int | None,
    ocr_backend: Literal["fake", "tesseract"],
    debug_image_path: Path | None,
    debug_regions_path: Path | None,
    preprocess_mode: Literal["none", "grayscale", "threshold"] | None,
    deskew: bool | None,
    segment_regions: bool,
    min_region_area: int,
    min_region_width: int,
    min_region_height: int,
    region_padding: int,
    tesseract_language: str,
    tesseract_psm: int | None,
    preset: PresetName,
) -> RecognitionConfig:
    config = RecognitionConfig(
        ocr_backend=ocr_backend,
        debug_image_path=debug_image_path,
        debug_regions_path=debug_regions_path,
        segment_regions=segment_regions,
        min_region_area=min_region_area,
        min_region_width=min_region_width,
        min_region_height=min_region_height,
        region_padding=region_padding,
        tesseract_language=tesseract_language,
        tesseract_psm=tesseract_psm,
    )
    config = apply_preset(config, preset)

    updates: dict[str, object] = {}
    if threshold is not None:
        updates["threshold"] = threshold
    if preprocess_mode is not None:
        updates["preprocess_mode"] = preprocess_mode
    if deskew is not None:
        updates["deskew"] = deskew

    if not updates:
        return config

    return config.model_copy(update=updates)
