from pathlib import Path

import cv2
import numpy as np
import pytest
from PIL import Image, ImageDraw

from handwriting.image.loader import load_image
from handwriting.image.preprocessing import (
    apply_threshold,
    convert_to_grayscale,
    deskew_image,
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


def test_deskew_image_keeps_image_mode_and_size() -> None:
    image = Image.new("RGB", (80, 40), color="white")

    deskewed_image = deskew_image(image)

    assert deskewed_image.mode == "RGB"
    assert deskewed_image.size == (80, 40)


def test_deskew_image_reduces_simple_rotation() -> None:
    image = Image.new("RGB", (160, 80), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((35, 35, 125, 42), fill="black")
    skewed_image = image.rotate(12, fillcolor="white")

    deskewed_image = deskew_image(skewed_image)

    assert _dark_pixel_bounding_box_height(deskewed_image) < (
        _dark_pixel_bounding_box_height(skewed_image)
    )


def _dark_pixel_bounding_box_height(image: Image.Image) -> int:
    image_array = np.array(image.convert("L"))
    _, thresholded = cv2.threshold(
        image_array,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU,
    )
    coordinates = cv2.findNonZero(thresholded)
    assert coordinates is not None

    _, _, _, height = cv2.boundingRect(coordinates)
    return height
