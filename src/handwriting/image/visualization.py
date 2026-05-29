from PIL import Image, ImageDraw

from handwriting.models import BoundingBox


def draw_bounding_boxes(
    image: Image.Image,
    boxes: list[BoundingBox],
    color: str = "red",
    width: int = 3,
) -> Image.Image:
    annotated = image.convert("RGB").copy()
    draw = ImageDraw.Draw(annotated)

    for box in boxes:
        draw.rectangle(
            (box.x, box.y, box.x + box.width, box.y + box.height),
            outline=color,
            width=width,
        )

    return annotated
