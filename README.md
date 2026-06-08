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

The project has a working local OCR pipeline with selectable OCR backends:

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
- optional deskew preprocessing
- configurable threshold
- structured `RecognitionResult` model
- optional OCR confidence metadata
- OCR backend protocol
- fake OCR backend for stable tests
- Tesseract OCR backend
- Tesseract language and page segmentation mode options
- PDF input support
- multi-page document recognition results
- public Python API
- Typer CLI
- optional CLI output file
- selectable OCR backend
- text, JSON, and Markdown output formats
- recognition report output
- batch directory processing
- evaluation report for comparing preprocessing variants
- OCR optimization workflow for selecting the best scored result
- workflow presets for printed, handwritten, and noisy inputs
- optional text region segmentation
- optional OCR per detected region
- debug image output
- debug region visualization
- documentation pages
- GitHub Actions CI
- public domain example images
- tests, linting, and type checking

Not implemented yet:

- advanced segmentation for complex pages
- trained handwriting model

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

Run the CLI on a PDF:

```bash
uv run handwriting-recognition document.pdf --output result.md --output-format markdown
```

PDF input is converted page by page and returned as a multi-page document result.
Reports for PDF input include `page_count`.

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

JSON output includes OCR confidence metadata when the selected backend provides it.
The fake backend returns `null` confidence because it is deterministic test data,
not real OCR.

Write Markdown output to a file:

```bash
uv run handwriting-recognition image.png --output-format markdown --output result.md
```

Write a workflow report:

```bash
uv run handwriting-recognition image.png --report report.json
```

The report contains the input path, image size, preprocessing mode, deskew flag,
OCR backend, confidence, detected region count, and output text length.

Process a directory of images:

```bash
uv run handwriting-recognition batch examples/ --output-dir results/
```

Batch mode writes one output file per image. It supports the same preprocessing,
OCR, output format, and preset options as single-image recognition. Batch mode
also accepts `.pdf` files.

Compare preprocessing variants on the same input:

```bash
uv run handwriting-recognition evaluate image.png --output evaluation.json
```

Evaluation mode runs OCR with `original`, `grayscale`, `threshold`, and
`threshold + deskew` variants. JSON output includes each variant's text,
confidence, region count, and text length. Markdown output is available for
human-readable reports:

```bash
uv run handwriting-recognition evaluate image.png --output-format markdown --output evaluation.md
```

Evaluation is meant for manual comparison, not as a formal accuracy benchmark.

Automatically choose the best scored OCR result:

```bash
uv run handwriting-recognition optimize image.png --output best.txt --report optimize.json
```

Optimization mode runs several preprocessing variants, scores each OCR output,
and writes the best text. Reports include every tested case, its score, and the
selected best case. The score is a heuristic based on OCR confidence, readable
characters, word count, text length, and noisy character penalties.

Markdown optimization reports are also available:

```bash
uv run handwriting-recognition optimize image.png --report optimize.md --output-format markdown
```

Use a workflow preset:

```bash
uv run handwriting-recognition image.png --preset printed
uv run handwriting-recognition image.png --preset handwritten
uv run handwriting-recognition image.png --preset noisy
```

Presets provide practical defaults:

- `printed`: threshold preprocessing, threshold `220`, Tesseract PSM `6`
- `handwritten`: no preprocessing, Tesseract PSM `11`
- `noisy`: threshold preprocessing, threshold `180`, deskew enabled, Tesseract PSM `6`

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

Correct a slightly rotated scan before OCR:

```bash
uv run handwriting-recognition image.png --deskew
```

The `--deskew` option runs after the selected preprocessing mode and before OCR,
debug image output, region segmentation, or region visualization.

Choose an OCR backend:

```bash
uv run handwriting-recognition image.png --ocr-backend fake
```

Use Tesseract after installing the system dependency:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract
```

Tune Tesseract for a specific language or page layout:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --tesseract-language fra
uv run handwriting-recognition image.png --ocr-backend tesseract --tesseract-psm 6
```

The `--tesseract-language` option defaults to `eng`. The `--tesseract-psm`
option maps to Tesseract's page segmentation mode and is useful when the image
layout is known, such as a single block of text.

Tune preprocessing for a specific image:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode none --output original.txt
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode grayscale --output grayscale.txt
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --output threshold.txt
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --deskew --output deskewed.txt
```

Save the image that is actually sent to OCR:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --debug-image debug.png
```

Run OCR per detected region:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --segment-regions
```

Save detected text regions as an annotated image:

```bash
uv run handwriting-recognition image.png --debug-regions regions.png
```

Tune region detection:

```bash
uv run handwriting-recognition image.png --segment-regions --min-region-area 100 --min-region-width 10 --min-region-height 5 --region-padding 4
```

Region options are useful when segmentation creates boxes that are too small,
too noisy, or too tight around the text.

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
    deskew=False,
    segment_regions=False,
    min_region_area=25,
    region_padding=0,
    tesseract_language="eng",
    tesseract_psm=None,
)
recognizer = HandwritingRecognizer(config=config)

result = recognizer.recognize("image.png")

print(result.text)
print(result.confidence)
```

When `segment_regions=True`, `result.regions` contains per-region text and bounding
boxes. Region results can also include per-region confidence values when the OCR
backend provides them.

## Examples

The `examples/` folder contains public domain sample images from Wikimedia
Commons with source attribution:

- a clear printed sample
- a simple handwriting sample
- an aged/noisier printed sample

```bash
uv run handwriting-recognition examples/printed-ocr-sample.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220
```

## Screenshots

Original example image:

![Original OCR example](docs/assets/example-original.png)

Preprocessed image sent to OCR:

![Preprocessed OCR example](docs/assets/example-preprocessed.png)

Detected text regions:

![Detected OCR regions](docs/assets/example-regions.png)

Example text output:

```text
fake recognized text
```

Example JSON output:

```json
{
  "text": "fake recognized text",
  "confidence": null,
  "regions": []
}
```

Example Markdown output:

```markdown
# Recognition Result

fake recognized text
```

## Documentation

- [Architecture](docs/architecture.md)
- [Usage](docs/usage.md)
- [Roadmap](docs/roadmap.md)
- [Evaluation Notes](docs/evaluation.md)
- [Verification Checklist](docs/verification.md)
- [Contributing](docs/contributing.md)
- [Development history](CHANGELOG.md)

## Learning Goals

This project was built to practice the full shape of a small OCR pipeline, not just
calling an OCR library directly. The main learning goals were:

- designing a clean Python package with a CLI and public API
- understanding how image preprocessing changes OCR results
- comparing OCR output across original, grayscale, and thresholded images
- correcting simple scan rotation before OCR
- detecting simple text regions and preserving reading order
- carrying OCR confidence through structured result models
- keeping OCR backends behind a small interface
- exposing useful OCR backend tuning without changing the public result shape
- designing CLI workflows for single-image and batch usage
- extending an image pipeline to multi-page PDF documents
- exporting the same recognition result as text, JSON, or Markdown
- documenting real limitations instead of hiding imperfect OCR results
- maintaining code quality with tests, typing, linting, and CI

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

Ideas for future improvements:

1. Improve segmentation on real handwritten pages.
2. Add stronger handwriting-focused OCR backends.
3. Add benchmark datasets with expected text.
4. Keep documentation and examples aligned with real OCR results.

## Limitations

This is a learning-focused local tool. It is not intended to compete with commercial
OCR services or large handwriting recognition platforms.

OCR quality depends heavily on image quality. The optimization score is a heuristic
for choosing a promising output, not a formal accuracy metric. Complex layouts,
messy handwriting, and noisy scans may still require manual tuning.
