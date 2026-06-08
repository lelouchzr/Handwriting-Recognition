import json
from pathlib import Path
from typing import Literal

import typer

from handwriting.cli.config import build_config
from handwriting.cli.workflow import recognize_file_or_exit
from handwriting.optimization import (
    OptimizationResult,
    build_optimization_result,
    default_optimization_variants,
    optimization_config,
    optimization_result_to_markdown,
)
from handwriting.presets import PresetName


def run_optimization(
    input_path: Path,
    output: Path | None = None,
    report: Path | None = None,
    report_format: Literal["json", "markdown"] = "json",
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
        threshold=None,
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
    for variant in default_optimization_variants():
        variant_config = optimization_config(base_config, variant)
        result = recognize_file_or_exit(input_path, variant_config)
        recognized_results.append((variant, result))

    optimization = build_optimization_result(
        input_path,
        base_config,
        recognized_results,
    )

    if output is None:
        typer.echo(optimization.best_case.text)
    else:
        output.write_text(optimization.best_case.text, encoding="utf-8")

    if report is not None:
        report.write_text(
            format_optimization_report(optimization, report_format),
            encoding="utf-8",
        )


def format_optimization_report(
    result: OptimizationResult,
    report_format: Literal["json", "markdown"],
) -> str:
    if report_format == "markdown":
        return optimization_result_to_markdown(result)

    return json.dumps(result.model_dump(), indent=2)
