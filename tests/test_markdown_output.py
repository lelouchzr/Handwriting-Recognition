from handwriting.models import (
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
)
from handwriting.output.markdown import result_to_markdown


def test_result_to_markdown_exports_recognition_result() -> None:
    result = RecognitionResult(text="hello world")

    exported = result_to_markdown(result)

    assert exported == "# Recognition Result\n\nhello world\n"


def test_result_to_markdown_exports_confidence_when_available() -> None:
    result = RecognitionResult(text="hello world", confidence=88.5)

    exported = result_to_markdown(result)

    assert exported == "# Recognition Result\n\nhello world\n\nConfidence: 88.50%\n"


def test_result_to_markdown_exports_document_result() -> None:
    result = DocumentRecognitionResult(
        text="page one",
        confidence=88.5,
        pages=[
            RecognizedPage(
                page_number=1,
                result=RecognitionResult(text="page one", confidence=88.5),
            )
        ],
    )

    exported = result_to_markdown(result)

    assert exported == (
        "# Recognition Result\n\n"
        "## Page 1\n\n"
        "page one\n\n"
        "Confidence: 88.50%\n"
    )
