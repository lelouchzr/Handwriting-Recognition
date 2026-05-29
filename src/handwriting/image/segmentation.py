"""Text region detection utilities."""

import cv2
import numpy as np
from PIL import Image

from handwriting.models import BoundingBox


def detect_text_regions(
    image: Image.Image,
    min_area: int = 25,
    min_width: int = 1,
    min_height: int = 1,
) -> list[BoundingBox]:
    grayscale = image.convert("L")
    image_array = np.array(grayscale)

    _, thresholded = cv2.threshold(
        image_array,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU,
    )
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 3))
    dilated = cv2.dilate(thresholded, kernel, iterations=1)
    contours, _ = cv2.findContours(
        dilated,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )
    boxes = []
    for contour in contours:
        x, y, width, height = cv2.boundingRect(contour)
        if width * height < min_area:
            continue
        if width < min_width or height < min_height:
            continue

        boxes.append(BoundingBox(x=x, y=y, width=width, height=height))

    return sorted(boxes, key=lambda box: (box.y, box.x))
