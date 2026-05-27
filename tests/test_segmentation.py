from PIL import Image, ImageDraw

from handwriting.image.segmentation import detect_text_regions


def test_detect_text_regions_finds_dark_region_on_light_background() -> None:
    image = Image.new("RGB", (100, 100), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((20, 30, 60, 50), fill="black")

    boxes = detect_text_regions(image)

    assert len(boxes) == 1
    assert boxes[0].x == 20
    assert boxes[0].y == 30
    assert boxes[0].width == 41
    assert boxes[0].height == 21
