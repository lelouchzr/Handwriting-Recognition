# Usage

Install dependencies:

```bash
uv sync --extra dev
```

Run with the fake backend:

```bash
uv run handwriting-recognition image.png
```

Run with Tesseract:

```bash
brew install tesseract
uv run handwriting-recognition image.png --ocr-backend tesseract
```

Choose preprocessing:

```bash
uv run handwriting-recognition image.png --preprocess-mode none
uv run handwriting-recognition image.png --preprocess-mode grayscale
uv run handwriting-recognition image.png --preprocess-mode threshold --threshold 220
```

Save debug images:

```bash
uv run handwriting-recognition image.png --debug-image debug.png
```

Enable region segmentation:

```bash
uv run handwriting-recognition image.png --segment-regions
```

Export formats:

```bash
uv run handwriting-recognition image.png --output-format text --output result.txt
uv run handwriting-recognition image.png --output-format json --output result.json
uv run handwriting-recognition image.png --output-format markdown --output result.md
```

Python API:

```python
from handwriting import HandwritingRecognizer, RecognitionConfig

config = RecognitionConfig(
    ocr_backend="tesseract",
    preprocess_mode="threshold",
    threshold=220,
    segment_regions=False,
)

recognizer = HandwritingRecognizer(config=config)
result = recognizer.recognize("image.png")

print(result.text)
```
