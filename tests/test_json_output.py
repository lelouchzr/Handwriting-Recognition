import json

from handwriting.models import RecognitionResult
from handwriting.output.json import result_to_json


def test_result_to_json_exports_recognition_result() -> None:
    result = RecognitionResult(text="hello world", confidence=88.5)

    exported = result_to_json(result)

    assert json.loads(exported) == {
        "text": "hello world",
        "confidence": 88.5,
        "regions": [],
    }
