from pathlib import Path

import typer

from handwriting.config import RecognitionConfig
from handwriting.recognizer import HandwritingRecognizer

app = typer.Typer()


@app.command()
def recognize(
    image_path: Path,
    output: Path | None = None,
    threshold: int = 128,
) -> None:
    config = RecognitionConfig(threshold=threshold)
    recognizer = HandwritingRecognizer(config=config)
    result = recognizer.recognize(image_path)

    if output is None:
        typer.echo(result.text)
        return

    output.write_text(result.text, encoding="utf-8")


if __name__ == "__main__":
    app()