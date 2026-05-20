from PIL import Image


def convert_to_grayscale(image: Image.Image) -> Image.Image:
    return image.convert("L")


def apply_threshold(image: Image.Image, threshold: int = 128) -> Image.Image:
    if not 0 <= threshold <= 255:
        raise ValueError("threshold must be between 0 and 255")

    grayscale_image = convert_to_grayscale(image)
    lookup_table = [0 if pixel < threshold else 255 for pixel in range(256)]

    return grayscale_image.point(lookup_table)


def preprocess_image(image: Image.Image, threshold: int = 128) -> Image.Image:
    return apply_threshold(image, threshold)