# Contributing

This is a small learning-focused portfolio project. Contributions should keep the
pipeline understandable and avoid turning the project into a full OCR platform.

## Development Setup

Install dependencies:

```bash
uv sync --extra dev
```

Run the quality checks:

```bash
uv run pytest
uv run ruff check .
uv run mypy
```

Build the package before publishing changes:

```bash
uv build
```

## Contribution Guidelines

- Keep changes small and focused.
- Add or update tests for public behavior.
- Prefer clear function boundaries over large abstractions.
- Document new CLI options in `README.md` and `docs/usage.md`.
- Keep generated root-level debug images and text outputs out of commits.
- Use the fake OCR backend for deterministic tests.
- Treat Tesseract checks as manual or integration checks because OCR output can
  vary by system and image.

## Scope

Good next contributions:

- preprocessing improvements
- better text region filtering
- deskewing for simple rotated scans
- clearer documentation or examples
- small metadata improvements in recognition results

Out of scope for now:

- cloud OCR APIs
- web applications
- user accounts or databases
- training a handwriting model from scratch
- complex multi-page document analysis
