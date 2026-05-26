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

The project currently has a working minimal pipeline with selectable OCR backends:

```text
CLI -> config -> recognizer -> image loading -> preprocessing -> OCR backend -> result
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
- Tesseract OCR backend
- public Python API
- Typer CLI
- optional CLI output file
- selectable OCR backend
- text, JSON, and Markdown output formats
- tests, linting, and type checking

Not implemented yet:

- text region or line segmentation
- debug image output

The fake OCR backend is still the default because it keeps tests and examples stable.
The Tesseract backend is available, but it requires the system `tesseract` program to
be installed separately.

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

Install dependencies:

```bash
uv sync --extra dev
```

To use the Tesseract backend locally, install the system package too:

```bash
brew install tesseract
```

The Python dependency `pytesseract` is installed by `uv`; the Homebrew command installs
the actual OCR engine that `pytesseract` calls.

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

Choose an output format:

```bash
uv run handwriting-recognition image.png --output-format text
uv run handwriting-recognition image.png --output-format json
uv run handwriting-recognition image.png --output-format markdown
```

Write JSON output to a file:

```bash
uv run handwriting-recognition image.png --output-format json --output result.json
```

Write Markdown output to a file:

```bash
uv run handwriting-recognition image.png --output-format markdown --output result.md
```

Change the preprocessing threshold:

```bash
uv run handwriting-recognition image.png --threshold 180
```

Choose a preprocessing mode:

```bash
uv run handwriting-recognition image.png --preprocess-mode none
uv run handwriting-recognition image.png --preprocess-mode grayscale
uv run handwriting-recognition image.png --preprocess-mode threshold
```

Preprocessing modes:

- `none`: send the loaded RGB image directly to OCR.
- `grayscale`: convert the image to grayscale before OCR.
- `threshold`: convert to grayscale, then force pixels to black or white.

The `--threshold` option only affects `threshold` mode.

Choose an OCR backend:

```bash
uv run handwriting-recognition image.png --ocr-backend fake
```

Use Tesseract after installing the system dependency:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract
```

Tune preprocessing for a specific image:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode none --output original.txt
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode grayscale --output grayscale.txt
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --output threshold.txt
```

Save the image that is actually sent to OCR:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --debug-image debug.png
```

OCR tuning is image-dependent. For one sample document, `threshold` mode with
`--threshold 220` recognized more section headings than the original or grayscale
modes. Other images may work better with `none`, `grayscale`, or a different
threshold value.

If Tesseract is not installed or is not available on `PATH`, the CLI exits with a
clear error message:

```text
Error: Tesseract is not installed or is not available on PATH. Install it with: brew install tesseract
```

## Python API

```python
from handwriting import HandwritingRecognizer, RecognitionConfig

config = RecognitionConfig(
    ocr_backend="fake",
    preprocess_mode="threshold",
    threshold=180,
)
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

1. Manually test the Tesseract backend on a real local image.
2. Add a small real-image smoke test that is skipped when Tesseract is unavailable.
3. Add basic segmentation only after single-image OCR works reliably.
4. Add result export formats once real recognition output exists.

## Limitations

This is a learning-focused local tool. It is not intended to compete with commercial
OCR services or large handwriting recognition platforms.

OCR quality depends heavily on image quality. Current preprocessing is intentionally
minimal and will improve over time.
