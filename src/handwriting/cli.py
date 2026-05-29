from pathlib import Path
from typing import Literal

import typer

from handwriting.config import RecognitionConfig
from handwriting.exceptions import OCRError
from handwriting.output.json import result_to_json
from handwriting.output.markdown import result_to_markdown
from handwriting.recognizer import HandwritingRecognizer

app = typer.Typer()


@app.command()
def recognize(
    image_path: Path,
    output: Path | None = None,
    threshold: int = 128,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    debug_image: Path | None = None,
    preprocess_mode: Literal["none", "grayscale", "threshold"] = "threshold",
    output_format: Literal["text", "json", "markdown"] = "text",
    segment_regions: bool = False,
) -> None:
    config = RecognitionConfig(
        threshold=threshold,
        ocr_backend=ocr_backend,
        debug_image_path=debug_image,
        preprocess_mode=preprocess_mode,
        segment_regions=segment_regions,
    )
    recognizer = HandwritingRecognizer(config=config)

    try:
        result = recognizer.recognize(image_path)
    except OCRError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1) from exc

    content = result.text
    if output_format == "json":
        content = result_to_json(result)
    elif output_format == "markdown":
        content = result_to_markdown(result)

    if output is None:
        typer.echo(content)
        return

    output.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    app()
