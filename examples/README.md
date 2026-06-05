# Examples

This folder contains local example assets for manual OCR testing.

## Files

- `printed-ocr-sample.png`: clear printed text sample.
- `printed-ocr-sample.pdf`: PDF version of the printed text sample for PDF
  workflow testing.
- `hello-handwriting-sample.jpg`: simple handwriting sample.
- `aged-ocr-sample.jpg`: older, noisier scanned text sample.

## Sources

- `hello-handwriting-sample.jpg` comes from Wikimedia Commons:
  <https://commons.wikimedia.org/wiki/File:Hello_handwriting_sample.JPG>
- `printed-ocr-sample.png` comes from Wikimedia Commons:
  <https://commons.wikimedia.org/wiki/File:Echantillon_OCR_Dickens_Ami_commun.png>
- `aged-ocr-sample.jpg` comes from Wikimedia Commons:
  <https://commons.wikimedia.org/wiki/File:Test_OCR_document_2.jpg>

The Wikimedia Commons pages list these files as public domain or public domain
marked. Check the source pages before reusing them outside this project.

## Try It

```bash
uv run handwriting-recognition examples/hello-handwriting-sample.jpg --ocr-backend tesseract
```

Try the printed sample:

```bash
uv run handwriting-recognition examples/printed-ocr-sample.png --ocr-backend tesseract --preprocess-mode threshold --threshold 220
```

Try the PDF sample:

```bash
uv run handwriting-recognition examples/printed-ocr-sample.pdf --output-format markdown --output result.md
```

Try the aged sample:

```bash
uv run handwriting-recognition examples/aged-ocr-sample.jpg --ocr-backend tesseract --preprocess-mode threshold --threshold 180
```
