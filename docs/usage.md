# Usage

Install dependencies:

```bash
uv sync --extra dev
```

Run with the fake backend:

```bash
uv run handwriting-recognition image.png
```

Run on a PDF:

```bash
uv run handwriting-recognition document.pdf --output result.md --output-format markdown
```

PDF files are converted page by page. JSON and Markdown outputs preserve page
structure.

Run with Tesseract:

```bash
brew install tesseract
uv run handwriting-recognition image.png --ocr-backend tesseract
```

Tune Tesseract:

```bash
uv run handwriting-recognition image.png --ocr-backend tesseract --tesseract-language fra
uv run handwriting-recognition image.png --ocr-backend tesseract --tesseract-psm 6
```

`--tesseract-language` defaults to `eng`. `--tesseract-psm` forwards a page
segmentation mode to Tesseract when the layout is known.

Choose preprocessing:

```bash
uv run handwriting-recognition image.png --preprocess-mode none
uv run handwriting-recognition image.png --preprocess-mode grayscale
uv run handwriting-recognition image.png --preprocess-mode threshold --threshold 220
```

Correct simple scan rotation before OCR:

```bash
uv run handwriting-recognition image.png --deskew
uv run handwriting-recognition image.png --preprocess-mode threshold --threshold 220 --deskew
```

Save debug images:

```bash
uv run handwriting-recognition image.png --debug-image debug.png
```

Save detected text regions:

```bash
uv run handwriting-recognition image.png --debug-regions regions.png
```

Enable region segmentation:

```bash
uv run handwriting-recognition image.png --segment-regions
```

Tune region segmentation:

```bash
uv run handwriting-recognition image.png --segment-regions --min-region-area 100 --min-region-width 10 --min-region-height 5 --region-padding 4
```

Export formats:

```bash
uv run handwriting-recognition image.png --output-format text --output result.txt
uv run handwriting-recognition image.png --output-format json --output result.json
uv run handwriting-recognition image.png --output-format markdown --output result.md
```

JSON and Markdown exports include OCR confidence when the backend provides it.
The default fake backend returns no confidence value.

Write a recognition report:

```bash
uv run handwriting-recognition image.png --report report.json
```

Use presets:

```bash
uv run handwriting-recognition image.png --preset printed
uv run handwriting-recognition image.png --preset handwritten
uv run handwriting-recognition image.png --preset noisy
```

Preset defaults:

- `printed`: threshold `220`, Tesseract PSM `6`
- `handwritten`: no preprocessing, Tesseract PSM `11`
- `noisy`: threshold `180`, deskew enabled, Tesseract PSM `6`

Batch process a directory:

```bash
uv run handwriting-recognition batch examples/ --output-dir results/
uv run handwriting-recognition batch examples/ --output-dir results/ --output-format json --report batch-report.json
```

Batch mode accepts `.jpg`, `.jpeg`, `.png`, and `.pdf` files.

Evaluate preprocessing variants:

```bash
uv run handwriting-recognition evaluate image.png --output evaluation.json
uv run handwriting-recognition evaluate image.png --threshold 190 --ocr-backend tesseract --output evaluation.json
uv run handwriting-recognition evaluate image.png --output-format markdown --output evaluation.md
```

Evaluation mode runs the same input through four variants:

- `original`
- `grayscale`
- `threshold`
- `threshold + deskew`

JSON output includes text, confidence, region count, and text length for each
case. Markdown output includes a summary table plus the text returned by each
variant. Use evaluation reports to compare preprocessing choices manually before
choosing a preset or CLI configuration.

Optimize OCR output:

```bash
uv run handwriting-recognition optimize image.png --output best.txt --report optimize.json
uv run handwriting-recognition optimize image.png --ocr-backend tesseract --output best.txt --report optimize.json
uv run handwriting-recognition optimize image.png --report optimize.md --output-format markdown
```

Optimization mode runs multiple preprocessing variants, scores their OCR output,
and returns the best scored text. The report includes every tested case and the
selected best case. The score is heuristic, not a formal accuracy metric.

Python API:

```python
from handwriting import HandwritingRecognizer, RecognitionConfig

config = RecognitionConfig(
    ocr_backend="tesseract",
    preprocess_mode="threshold",
    threshold=220,
    deskew=True,
    segment_regions=False,
    min_region_area=25,
    region_padding=0,
    tesseract_language="eng",
    tesseract_psm=6,
)

recognizer = HandwritingRecognizer(config=config)
result = recognizer.recognize("image.png")

print(result.text)
print(result.confidence)
```
