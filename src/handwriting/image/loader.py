from pathlib import Path

from PIL import Image

from handwriting.exceptions import ImageLoadError

SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def validate_image_path(path: str | Path) -> Path:
    image_path = Path(path)

    if not image_path.exists():
        raise ImageLoadError(f"Image file does not exist: {image_path}")
    if not image_path.is_file():
        raise ImageLoadError(f"Image path is not a file: {image_path}")
    
    if image_path.suffix.lower() not in SUPPORTED_IMAGE_EXTENSIONS:
        raise ImageLoadError(
            f"Unsupported image format: {image_path.suffix}. "
            f"Supported formats: {', '.join(sorted(SUPPORTED_IMAGE_EXTENSIONS))}"
        )
    
    return image_path


def load_image(path: str | Path) -> Image.Image:
    validated_path = validate_image_path(path)
    image = Image.open(validated_path)

    source_image: Image.Image = image
    if image.mode == "P" and "transparency" in image.info:
        source_image = image.convert("RGBA")

    return source_image.convert("RGB")