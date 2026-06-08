from pathlib import Path
from typing import Annotated, Literal

import typer

from handwriting.cli.batch import run_batch
from handwriting.cli.config import build_config
from handwriting.cli.evaluate import run_evaluation
from handwriting.cli.formatting import format_result
from handwriting.cli.optimize import run_optimization
from handwriting.cli.workflow import recognize_file_or_exit, write_report
from handwriting.presets import PresetName

app = typer.Typer()


@app.command()
def main(
    args: Annotated[list[str], typer.Argument()],
    output: Path | None = None,
    output_dir: Path | None = None,
    threshold: int | None = None,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    debug_image: Path | None = None,
    debug_regions: Path | None = None,
    preprocess_mode: Literal["none", "grayscale", "threshold"] | None = None,
    deskew: bool | None = None,
    output_format: Literal["text", "json", "markdown"] = "text",
    segment_regions: bool = False,
    min_region_area: int = 25,
    min_region_width: int = 1,
    min_region_height: int = 1,
    region_padding: int = 0,
    tesseract_language: str = "eng",
    tesseract_psm: int | None = None,
    preset: PresetName = "none",
    report: Path | None = None,
) -> None:
    if args[0] == "batch":
        if len(args) != 2:
            typer.echo("Error: batch requires an input directory", err=True)
            raise typer.Exit(code=1)
        if output_dir is None:
            typer.echo("Error: batch requires --output-dir", err=True)
            raise typer.Exit(code=1)

        run_batch(
            input_dir=Path(args[1]),
            output_dir=output_dir,
            threshold=threshold,
            ocr_backend=ocr_backend,
            preprocess_mode=preprocess_mode,
            deskew=deskew,
            output_format=output_format,
            segment_regions=segment_regions,
            min_region_area=min_region_area,
            min_region_width=min_region_width,
            min_region_height=min_region_height,
            region_padding=region_padding,
            tesseract_language=tesseract_language,
            tesseract_psm=tesseract_psm,
            preset=preset,
            report=report,
        )
        return

    if args[0] == "optimize":
        if len(args) != 2:
            typer.echo("Error: optimize requires one input path", err=True)
            raise typer.Exit(code=1)

        run_optimization(
            input_path=Path(args[1]),
            output=output,
            report=report,
            report_format="markdown" if output_format == "markdown" else "json",
            ocr_backend=ocr_backend,
            segment_regions=segment_regions,
            min_region_area=min_region_area,
            min_region_width=min_region_width,
            min_region_height=min_region_height,
            region_padding=region_padding,
            tesseract_language=tesseract_language,
            tesseract_psm=tesseract_psm,
            preset=preset,
        )
        return

    if args[0] == "evaluate":
        if len(args) != 2:
            typer.echo("Error: evaluate requires one input path", err=True)
            raise typer.Exit(code=1)

        run_evaluation(
            input_path=Path(args[1]),
            output=output,
            output_format="markdown" if output_format == "markdown" else "json",
            threshold=threshold if threshold is not None else 220,
            ocr_backend=ocr_backend,
            segment_regions=segment_regions,
            min_region_area=min_region_area,
            min_region_width=min_region_width,
            min_region_height=min_region_height,
            region_padding=region_padding,
            tesseract_language=tesseract_language,
            tesseract_psm=tesseract_psm,
            preset=preset,
        )
        return

    if len(args) != 1:
        typer.echo("Error: expected one input path", err=True)
        raise typer.Exit(code=1)

    input_path = Path(args[0])
    config = build_config(
        threshold=threshold,
        ocr_backend=ocr_backend,
        debug_image_path=debug_image,
        debug_regions_path=debug_regions,
        preprocess_mode=preprocess_mode,
        deskew=deskew,
        segment_regions=segment_regions,
        min_region_area=min_region_area,
        min_region_width=min_region_width,
        min_region_height=min_region_height,
        region_padding=region_padding,
        tesseract_language=tesseract_language,
        tesseract_psm=tesseract_psm,
        preset=preset,
    )

    result = recognize_file_or_exit(input_path, config)
    content = format_result(result, output_format)

    if output is None:
        typer.echo(content)
    else:
        output.write_text(content, encoding="utf-8")

    if report is not None:
        write_report(report, input_path, config, result)


if __name__ == "__main__":
    app()
