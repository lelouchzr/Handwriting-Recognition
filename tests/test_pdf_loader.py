from pathlib import Path

from PIL import Image

from handwriting.document.pdf import load_pdf_pages


def test_load_pdf_pages_returns_pillow_images(tmp_path: Path) -> None:
    pdf_path = tmp_path / "document.pdf"
    first_page = Image.new("RGB", (20, 10), color="white")
    second_page = Image.new("RGB", (20, 10), color="white")
    first_page.save(pdf_path, save_all=True, append_images=[second_page])

    pages = load_pdf_pages(pdf_path)

    assert len(pages) == 2
    assert pages[0].mode == "RGB"
    assert pages[1].mode == "RGB"
