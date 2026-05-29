# Examples

This folder contains local example assets for manual OCR testing.

## Sources

- `hello-handwriting-sample.jpg` comes from Wikimedia Commons:
  <https://commons.wikimedia.org/wiki/File:Hello_handwriting_sample.JPG>

The file is public domain. The Wikimedia Commons page lists it as released into
the public domain by the copyright holder.

## Try It

```bash
uv run handwriting-recognition examples/hello-handwriting-sample.jpg --ocr-backend tesseract
```

Try different preprocessing modes:

```bash
uv run handwriting-recognition examples/hello-handwriting-sample.jpg --ocr-backend tesseract --preprocess-mode none
uv run handwriting-recognition examples/hello-handwriting-sample.jpg --ocr-backend tesseract --preprocess-mode threshold --threshold 220
```
