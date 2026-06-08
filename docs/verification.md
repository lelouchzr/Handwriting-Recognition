# Verification Checklist

Run these checks before pushing changes or building a distribution:

```bash
uv run pytest
uv run ruff check .
uv run mypy
uv build
```

Verify the CLI on the included examples:

```bash
uv run handwriting-recognition examples/printed-ocr-sample.png --output-format text
uv run handwriting-recognition examples/printed-ocr-sample.png --output-format json
uv run handwriting-recognition examples/printed-ocr-sample.png --output-format markdown
uv run handwriting-recognition examples/printed-ocr-sample.png --report report.json
uv run handwriting-recognition examples/printed-ocr-sample.png --preset printed
uv run handwriting-recognition batch examples/ --output-dir results/
uv run handwriting-recognition examples/printed-ocr-sample.pdf --output result.md --output-format markdown
uv run handwriting-recognition examples/printed-ocr-sample.png --deskew
uv run handwriting-recognition examples/printed-ocr-sample.png --debug-image debug.png
uv run handwriting-recognition examples/printed-ocr-sample.png --debug-regions regions.png
uv run handwriting-recognition evaluate examples/printed-ocr-sample.png --output evaluation.json
uv run handwriting-recognition evaluate examples/printed-ocr-sample.png --output-format markdown --output evaluation.md
uv run handwriting-recognition optimize examples/printed-ocr-sample.png --output best.txt --report optimize.json
uv run handwriting-recognition optimize examples/printed-ocr-sample.png --report optimize.md --output-format markdown
```

For real Tesseract checks, install the system binary first:

```bash
brew install tesseract
uv run handwriting-recognition examples/printed-ocr-sample.png --ocr-backend tesseract
uv run handwriting-recognition examples/printed-ocr-sample.png --ocr-backend tesseract --tesseract-language eng --tesseract-psm 6
```

Before committing:

- Do not commit local root-level debug images or text outputs.
- Keep example sources documented in `examples/README.md`.
- Make sure README commands still match the CLI help output.
