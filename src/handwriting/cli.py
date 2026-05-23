from pathlib import Path
from typing import Literal

import typer

from handwriting.config import RecognitionConfig
from handwriting.exceptions import OCRError
from handwriting.recognizer import HandwritingRecognizer

app = typer.Typer()


@app.command()
def recognize(
    image_path: Path,
    output: Path | None = None,
    threshold: int = 128,
    ocr_backend: Literal["fake", "tesseract"] = "fake",
    preprocess: bool = True,
    debug_image: Path | None = None,
    preprocess_mode: Literal["none", "grayscale", "threshold"] = "threshold",
) -> None:
    config = RecognitionConfig(
        threshold=threshold,
        ocr_backend=ocr_backend,
        preprocess=preprocess,
        debug_image_path=debug_image,
        preprocess_mode=preprocess_mode,
    )
    recognizer = HandwritingRecognizer(config=config)

    try:
        result = recognizer.recognize(image_path)
    except OCRError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1) from exc

    if output is None:
        typer.echo(result.text)
        return

    output.write_text(result.text, encoding="utf-8")


if __name__ == "__main__":
    app()
