from pathlib import Path

import pytest
from PIL import Image

from handwriting.image.loader import load_image
from handwriting.image.preprocessing import (
    apply_threshold,
    convert_to_grayscale,
    preprocess_image,
)


def test_convert_to_grayscale_converts_image_to_grayscale(tmp_path: Path) -> None:
    image_temp = Image.new(
        mode="RGB",
        size=(10, 10),
        color="white",
    )
    image_path = tmp_path / "output.png"
    image_temp.save(image_path)

    loaded_image = load_image(image_path)
    grayscale_image = convert_to_grayscale(loaded_image)

    assert grayscale_image.mode == "L"
    assert grayscale_image.size == (10, 10)


def test_apply_threshold_applies_threshold_to_image() -> None:
    image = Image.new("L", (2, 1))
    image.putdata([50, 200])

    thresholded_image = apply_threshold(image, threshold=128)

    assert list(thresholded_image.get_flattened_data()) == [0, 255]


def test_apply_threshold_rejects_threshold_below_zero() -> None:
    image = Image.new("L", (1, 1))

    with pytest.raises(ValueError):
        apply_threshold(image, threshold=-1)


def test_apply_threshold_rejects_threshold_above_255() -> None:
    image = Image.new("L", (1, 1))

    with pytest.raises(ValueError):
        apply_threshold(image, threshold=256)


def test_preprocess_image_converts_rgb_image_to_thresholded_grayscale() -> None:
    image = Image.new("RGB", (2, 1))
    image.putdata([(50, 50, 50), (200, 200, 200)])

    preprocessed_image = preprocess_image(image, threshold=128)

    assert preprocessed_image.mode == "L"
    assert list(preprocessed_image.get_flattened_data()) == [0, 255]