import json
from pathlib import Path
from typing import Literal

import typer

from handwriting.cli.config import build_config
from handwriting.cli.workflow import recognize_file_or_exit
from handwriting.config import RecognitionConfig
from handwriting.evaluation import (
    EvaluationVariant,
    build_evaluation_result,
    default_evaluation_variants,
)
from handwriting.presets import PresetName


def run_evaluation(
    input_path: Path,
    output: Path | None = None,
    threshold: int = 220,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    segment_regions: bool = False,
    min_region_area: int = 25,
    min_region_width: int = 1,
    min_region_height: int = 1,
    region_padding: int = 0,
    tesseract_language: str = "eng",
    tesseract_psm: int | None = None,
    preset: PresetName = "none",
) -> None:
    base_config = build_config(
        threshold=threshold,
        ocr_backend=ocr_backend,
        debug_image_path=None,
        debug_regions_path=None,
        preprocess_mode=None,
        deskew=None,
        segment_regions=segment_regions,
        min_region_area=min_region_area,
        min_region_width=min_region_width,
        min_region_height=min_region_height,
        region_padding=region_padding,
        tesseract_language=tesseract_language,
        tesseract_psm=tesseract_psm,
        preset=preset,
    )

    recognized_results = []
    for variant in default_evaluation_variants(threshold):
        variant_config = evaluation_config(base_config, variant)
        result = recognize_file_or_exit(input_path, variant_config)
        recognized_results.append((variant, result))

    evaluation = build_evaluation_result(input_path, base_config, recognized_results)
    content = json.dumps(evaluation.model_dump(), indent=2)

    if output is None:
        typer.echo(content)
    else:
        output.write_text(content, encoding="utf-8")


def evaluation_config(
    base_config: RecognitionConfig,
    variant: EvaluationVariant,
) -> RecognitionConfig:
    return base_config.model_copy(
        update={
            "preprocess_mode": variant.preprocess_mode,
            "deskew": variant.deskew,
            "threshold": variant.threshold
            if variant.threshold is not None
            else base_config.threshold,
        }
    )
