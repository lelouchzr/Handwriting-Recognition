# Development History

## Portfolio baseline

- Completed the portfolio baseline.
- Updated README, roadmap, and verification checklist for the final portfolio milestone.
- Verified the full test, lint, type-check, build, and CLI verification workflow.

## OCR output optimization

- Added the `optimize` CLI workflow.
- Added OCR output scoring based on confidence, readable characters, word count,
  text length, and noisy character penalties.
- Added JSON and Markdown optimization reports.
- Added tests and documentation for optimization.

## Markdown evaluation reports

- Added Markdown output for evaluation reports.
- Added a project changelog.
- Updated documentation for evaluation JSON and Markdown usage.

## Preprocessing evaluation

- Added the `evaluate` CLI workflow.
- Added JSON evaluation reports for comparing preprocessing variants.
- Added tests and documentation for evaluation reports.

## CLI module organization

- Refactored CLI internals into focused workflow modules.
- Kept user-facing CLI behavior unchanged.

## PDF input

- Added PDF input support.
- Added multi-page document recognition results.
- Added PDF support for JSON, Markdown, reports, and batch processing.

## Reports, batch processing and presets

- Added recognition reports.
- Added batch directory processing.
- Added workflow presets for printed, handwritten, and noisy inputs.

## Tesseract options

- Added Tesseract language and page segmentation mode options.

## OCR confidence metadata

- Added OCR confidence metadata to structured results and exports.

## Deskew preprocessing

- Added deskew preprocessing for simple rotated scans.

## Initial OCR pipeline

- Added the first complete OCR pipeline with CLI, OCR backend abstraction,
  exports, segmentation, debug images, docs, examples, and CI.
