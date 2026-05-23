from pathlib import Path

import pytest
from PIL import Image

from handwriting.exceptions import ImageLoadError
from handwriting.image.loader import load_image, validate_image_path


def test_validate_image_path_accepts_supported_file(tmp_path: Path) -> None:
    image_path = tmp_path / "notes.jpg"
    image_path.write_bytes(b"fake image content")

    assert validate_image_path(image_path) == image_path


def test_validate_image_path_rejects_missing_file(tmp_path: Path) -> None:
    image_path = tmp_path / "missing.jpg"

    with pytest.raises(ImageLoadError):
        validate_image_path(image_path)


def test_validate_image_path_rejects_directory(tmp_path: Path) -> None:
    with pytest.raises(ImageLoadError):
        validate_image_path(tmp_path)


def test_validate_image_path_rejects_unsupported_extension(tmp_path: Path) -> None:
    file_path = tmp_path / "notes.txt"
    file_path.write_text("not an image")

    with pytest.raises(ImageLoadError):
        validate_image_path(file_path)


def test_load_image_returns_rgb_image(tmp_path: Path) -> None:
    image_temp = Image.new(mode="RGB", size=(10, 10), color="white",)
    image_path = tmp_path / "output.png"
    image_temp.save(image_path)

    loaded_image = load_image(image_path)

    assert loaded_image.mode == "RGB"
    assert loaded_image.size == (10, 10)


def test_load_image_handles_palette_transparency(tmp_path: Path) -> None:
    image_path = tmp_path / "transparent_palette.png"

    image = Image.new("P", (10, 10))
    image.info["transparency"] = 0
    image.save(image_path)

    loaded_image = load_image(image_path)

    assert loaded_image.mode == "RGB"
    assert loaded_image.size == (10, 10)