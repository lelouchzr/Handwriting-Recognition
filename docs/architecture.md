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

## Preprocessing

`handwriting.image.preprocessing` contains small image transformations:

- grayscale conversion
- thresholding
- a minimal preprocessing pipeline

The recognizer supports three preprocessing modes:

- `none`
- `grayscale`
- `threshold`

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
- `TesseractBackend` for local OCR through `pytesseract`

## Results

`RecognitionResult` keeps a simple `text` field for common usage and an optional
list of `RecognizedRegion` values when region segmentation is enabled.

## Outputs

The CLI can write results as:

- plain text
- JSON
- Markdown
