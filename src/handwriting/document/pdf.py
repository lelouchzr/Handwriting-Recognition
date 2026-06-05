from pathlib import Path

import pypdfium2 as pdfium  # type: ignore[import-untyped]
from PIL import Image


def load_pdf_pages(path: Path, scale: float = 2.0) -> list[Image.Image]:
    document = pdfium.PdfDocument(path)
    pages = []
    try:
        for page in document:
            bitmap = page.render(scale=scale)
            pages.append(bitmap.to_pil().convert("RGB"))
    finally:
        document.close()

    return pages
