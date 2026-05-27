from PIL import Image, ImageDraw

from handwriting.image.segmentation import detect_text_regions


def test_detect_text_regions_finds_dark_region_on_light_background() -> None:
    image = Image.new("RGB", (100, 100), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((20, 30, 60, 50), fill="black")

    boxes = detect_text_regions(image)

    assert len(boxes) == 1

    box = boxes[0]
    assert box.x <= 20
    assert box.y <= 30
    assert box.x + box.width >= 61
    assert box.y + box.height >= 51


def test_detect_text_regions_merges_nearby_dark_regions() -> None:
    image = Image.new("RGB", (100, 100), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((20, 30, 30, 40), fill="black")
    draw.rectangle((38, 30, 48, 40), fill="black")

    boxes = detect_text_regions(image)

    assert len(boxes) == 1


def test_detect_text_regions_ignores_small_noise() -> None:
    image = Image.new("RGB", (100, 100), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((5, 5, 5, 5), fill="black")
    draw.rectangle((20, 30, 60, 50), fill="black")

    boxes = detect_text_regions(image, min_area=100)

    assert len(boxes) == 1
    assert boxes[0].x <= 20
