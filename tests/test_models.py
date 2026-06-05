from handwriting.models import (
    BoundingBox,
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
    RecognizedRegion,
)


def test_recognition_result_stores_text() -> None:
    result = RecognitionResult(text="hello world")

    assert result.text == "hello world"
    assert result.confidence is None
    assert result.regions == []


def test_recognition_result_stores_confidence() -> None:
    result = RecognitionResult(text="hello world", confidence=87.5)

    assert result.confidence == 87.5


def test_bounding_box_stores_region_coordinates() -> None:
    box = BoundingBox(x=10, y=20, width=30, height=40)

    assert box.x == 10
    assert box.y == 20
    assert box.width == 30
    assert box.height == 40


def test_recognized_region_stores_text_and_bounding_box() -> None:
    box = BoundingBox(x=1, y=2, width=3, height=4)
    region = RecognizedRegion(text="hello", bounding_box=box, confidence=91.0)

    assert region.text == "hello"
    assert region.bounding_box == box
    assert region.confidence == 91.0


def test_document_recognition_result_stores_pages() -> None:
    page = RecognizedPage(
        page_number=1,
        result=RecognitionResult(text="hello", confidence=90.0),
    )
    result = DocumentRecognitionResult(
        text="hello",
        confidence=90.0,
        pages=[page],
    )

    assert result.text == "hello"
    assert result.confidence == 90.0
    assert result.pages == [page]
