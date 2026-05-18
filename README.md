# Python Handwriting Recognition

A small portfolio project for building a local handwriting recognition pipeline in Python.

The goal is to learn and demonstrate a clear OCR workflow:

1. Load an image.
2. Preprocess it for OCR.
3. Detect text regions or lines.
4. Run one OCR backend.
5. Return structured text results.
6. Export the result in a useful format.

This project is intentionally scoped as a learning project, not a full OCR platform.

## Current Status

Phase 1: project foundation.

The package imports successfully and has a first smoke test. Image loading, preprocessing,
OCR, segmentation, and CLI behavior will be added step by step.

## Development

Install development dependencies:

```bash
uv sync --extra dev
```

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
