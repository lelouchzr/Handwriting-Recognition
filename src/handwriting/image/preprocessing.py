import cv2
import numpy as np
from PIL import Image


def convert_to_grayscale(image: Image.Image) -> Image.Image:
    return image.convert("L")


def apply_threshold(image: Image.Image, threshold: int = 128) -> Image.Image:
    if not 0 <= threshold <= 255:
        raise ValueError("threshold must be between 0 and 255")

    grayscale_image = convert_to_grayscale(image)
    lookup_table = [0 if pixel < threshold else 255 for pixel in range(256)]

    return grayscale_image.point(lookup_table)


def deskew_image(image: Image.Image) -> Image.Image:
    grayscale_image = convert_to_grayscale(image)
    image_array = np.array(grayscale_image)

    _, thresholded = cv2.threshold(
        image_array,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU,
    )
    coordinates = cv2.findNonZero(thresholded)
    if coordinates is None:
        return image.copy()

    angle = cv2.minAreaRect(coordinates)[-1]
    if angle < -45:
        rotation_angle = 90 + angle
    else:
        rotation_angle = angle

    if abs(rotation_angle) < 0.1:
        return image.copy()

    center = (image.width / 2, image.height / 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, rotation_angle, 1.0)
    rotated = cv2.warpAffine(
        np.array(image),
        rotation_matrix,
        (image.width, image.height),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE,
    )

    return Image.fromarray(rotated).convert(image.mode)


def preprocess_image(image: Image.Image, threshold: int = 128) -> Image.Image:
    return apply_threshold(image, threshold)
