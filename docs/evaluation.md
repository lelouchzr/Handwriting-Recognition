# Evaluation Notes

These notes summarize manual OCR checks on the example images. The goal is not
to claim perfect accuracy; it is to understand where the current pipeline works
and where it needs improvement.

## Commands

Printed sample:

```bash
uv run handwriting-recognition examples/printed-ocr-sample.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220 --output docs/assets/printed-output.txt
```

Handwriting sample:

```bash
uv run handwriting-recognition examples/hello-handwriting-sample.jpg --ocr-backend tesseract --preprocess-mode none --output docs/assets/handwritten-output.txt
```

Aged sample:

```bash
uv run handwriting-recognition examples/aged-ocr-sample.jpg --ocr-backend tesseract --preprocess-mode threshold --threshold 180 --output docs/assets/aged-output.txt
```

## Results

| Image | Type | Current result |
| --- | --- | --- |
| `printed-ocr-sample.png` | printed text | Produces substantial text, but with OCR errors and duplicated/noisy fragments. |
| `hello-handwriting-sample.jpg` | handwriting | Produces no useful text with Tesseract in the current setup. |
| `aged-ocr-sample.jpg` | aged scan | Produces text, but accuracy is poor because the scan is noisy and degraded. |

## Takeaways

- Tesseract works best on printed text.
- The current preprocessing is useful, but threshold values are image-dependent.
- Basic Tesseract is not enough for many handwritten notes.
- Region segmentation is helpful for debugging layout, but it still needs tuning
  before it should be enabled by default.
