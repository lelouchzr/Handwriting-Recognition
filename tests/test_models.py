from handwriting.models import BoundingBox, RecognitionResult


def test_recognition_result_stores_text() -> None:
    result = RecognitionResult(text="hello world")

    assert result.text == "hello world"


def test_bounding_box_stores_region_coordinates() -> None:
    box = BoundingBox(x=10, y=20, width=30, height=40)

    assert box.x == 10
    assert box.y == 20
    assert box.width == 30
    assert box.height == 40
