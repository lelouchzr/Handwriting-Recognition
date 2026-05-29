from PIL import Image

from handwriting.image.visualization import draw_bounding_boxes
from handwriting.models import BoundingBox


def test_draw_bounding_boxes_returns_rgb_image() -> None:
    image = Image.new("RGB", (50, 50), color="white")
    boxes = [BoundingBox(x=10, y=10, width=20, height=15)]

    annotated = draw_bounding_boxes(image, boxes)

    assert annotated.mode == "RGB"
    assert annotated.size == (50, 50)
    assert annotated.getpixel((10, 10)) == (255, 0, 0)
