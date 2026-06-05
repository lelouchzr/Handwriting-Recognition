import json

from handwriting.models import (
    DocumentRecognitionResult,
    RecognitionResult,
    RecognizedPage,
)
from handwriting.output.json import result_to_json


def test_result_to_json_exports_recognition_result() -> None:
    result = RecognitionResult(text="hello world", confidence=88.5)

    exported = result_to_json(result)

    assert json.loads(exported) == {
        "text": "hello world",
        "confidence": 88.5,
        "regions": [],
    }


def test_result_to_json_exports_document_result() -> None:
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

    exported = result_to_json(result)

    assert json.loads(exported) == {
        "text": "page one",
        "confidence": 88.5,
        "pages": [
            {
                "page_number": 1,
                "result": {
                    "text": "page one",
                    "confidence": 88.5,
                    "regions": [],
                },
            }
        ],
    }
