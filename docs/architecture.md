# Architecture

The project is organized as a small OCR pipeline:

```text
input image
-> image loader
-> preprocessing
-> optional text region segmentation
-> OCR backend
-> result model
-> output formatter
```

## Image Loading

`handwriting.image.loader` validates image paths, supports common image extensions,
loads images with Pillow, and normalizes loaded images to RGB.

## PDF Loading

`handwriting.document.pdf` converts PDF pages to RGB Pillow images with
`pypdfium2`. The CLI sends each rendered page through the same recognizer pipeline
used for normal images.

## Preprocessing

`handwriting.image.preprocessing` contains small image transformations:

- grayscale conversion
- thresholding
- deskewing for simple rotated scans
- a minimal preprocessing pipeline

The recognizer supports three preprocessing modes:

- `none`
- `grayscale`
- `threshold`

Deskewing is optional and runs after the selected preprocessing mode. It detects
the dominant angle of dark pixels with OpenCV and rotates the image before debug
output, segmentation, or OCR.

## Segmentation

`handwriting.image.segmentation` uses OpenCV to detect dark regions on a light
background. It applies thresholding, dilation, contour detection, size filtering,
and top-to-bottom / left-to-right sorting.

Segmentation is optional because OCR quality depends heavily on the input image.
The CLI exposes minimum area, width, height, and crop padding controls for tuning
simple pages.

## OCR Backends

Backends follow the `OCRBackend` protocol:

```python
def recognize(self, image: Image.Image) -> RecognitionResult:
    ...
```

Current backends:

- `FakeOCRBackend` for stable tests and architecture checks
- `TesseractBackend` for local OCR through `pytesseract`, including average
  confidence when Tesseract provides word-level confidence values

The Tesseract backend accepts language and page segmentation mode options from
`RecognitionConfig`. These options stay behind the backend abstraction, so the
rest of the pipeline still works with the generic `OCRBackend` protocol.

## Results

`RecognitionResult` keeps a simple `text` field for common usage, an optional
`confidence` value, and an optional list of `RecognizedRegion` values when region
segmentation is enabled.

`DocumentRecognitionResult` stores combined text plus a list of `RecognizedPage`
values for multi-page PDF input.

When OCR runs per region, the recognizer preserves each region confidence and
computes an average confidence for the full result when possible.

## Outputs

The CLI can write results as:

- plain text
- JSON
- Markdown

## Workflow Layer

The CLI package is split into focused modules:

- `handwriting.cli.app` defines the Typer app and command options
- `handwriting.cli.config` converts CLI options into `RecognitionConfig`
- `handwriting.cli.workflow` runs single-file image or PDF recognition
- `handwriting.cli.batch` handles directory processing
- `handwriting.cli.formatting` converts results to text, JSON, or Markdown
- `handwriting.cli.optimize` runs OCR optimization and report writing

This layer includes:

- reports summarize one recognition run as JSON metadata
- batch processing applies the same config to every supported image or PDF in a folder
- evaluation compares several preprocessing variants on the same input and can
  export JSON or Markdown reports
- optimization scores several OCR outputs and selects the best result
- presets translate common OCR scenarios into practical defaults

This layer sits above the recognizer and does not change the core public Python
API.
