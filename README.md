# Python Handwriting Recognition

A small portfolio project for building a local handwriting recognition pipeline in Python.

The goal is to learn and demonstrate a clear OCR workflow without turning the project
into a full OCR platform:

1. Load an image.
2. Preprocess it for OCR.
3. Detect text regions or lines.
4. Run one OCR backend.
5. Return structured text results.
6. Export the result in a useful format.

This project is intentionally scoped as a learning project, not a full OCR platform.

## Current Status

The project currently has a working minimal pipeline using a fake OCR backend:

```text
CLI -> config -> recognizer -> image loading -> preprocessing -> fake OCR -> result
```

Implemented so far:

- Python package foundation with `src/` layout
- image path validation
- image loading with Pillow
- RGB conversion for loaded images
- grayscale preprocessing
- threshold preprocessing
- configurable threshold
- structured `RecognitionResult` model
- OCR backend protocol
- fake OCR backend for stable tests
- public Python API
- Typer CLI
- optional CLI output file
- tests, linting, and type checking

Not implemented yet:

- real OCR backend
- text region or line segmentation
- Markdown or JSON export
- debug image output

The fake OCR backend is intentional at this stage. It lets the architecture and tests
stabilize before adding a real OCR dependency.

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

Install dependencies:

```bash
uv sync --extra dev
```

## Usage

Run the CLI on an image:

```bash
uv run handwriting-recognition image.png
```

For now, this prints text from the fake OCR backend:

```text
fake recognized text
```

Write the result to a file:

```bash
uv run handwriting-recognition image.png --output result.txt
```

Change the preprocessing threshold:

```bash
uv run handwriting-recognition image.png --threshold 180
```

## Python API

```python
from handwriting import HandwritingRecognizer, RecognitionConfig

config = RecognitionConfig(threshold=180)
recognizer = HandwritingRecognizer(config=config)

result = recognizer.recognize("image.png")

print(result.text)
```

## Development

Run tests:

```bash
uv run pytest
```

Run linting:

```bash
uv run ruff check .
```

Run type checking:

```bash
uv run mypy
```

## Roadmap

Next planned steps:

1. Add a real OCR backend.
2. Keep backend-specific behavior behind the `OCRBackend` protocol.
3. Add basic segmentation only after single-image OCR works.
4. Add result export formats once real recognition output exists.

## Limitations

This is a learning-focused local tool. It is not intended to compete with commercial
OCR services or large handwriting recognition platforms.
