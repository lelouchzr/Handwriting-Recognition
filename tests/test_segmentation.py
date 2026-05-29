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


def test_detect_text_regions_sorts_regions_top_to_bottom_left_to_right() -> None:
    image = Image.new("RGB", (120, 120), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((70, 70, 90, 80), fill="black")
    draw.rectangle((20, 20, 40, 30), fill="black")
    draw.rectangle((70, 20, 90, 30), fill="black")

    boxes = detect_text_regions(image)

    assert len(boxes) == 3
    assert boxes[0].x <= 20
    assert boxes[1].x <= 70
    assert boxes[2].y <= 70


def test_detect_text_regions_filters_by_min_width_and_height() -> None:
    image = Image.new("RGB", (100, 100), color="white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 12, 40), fill="black")
    draw.rectangle((30, 30, 60, 50), fill="black")

    boxes = detect_text_regions(image, min_width=20, min_height=10)

    assert len(boxes) == 1
    assert boxes[0].x <= 30
