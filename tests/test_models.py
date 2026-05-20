from handwriting.models import RecognitionResult


def test_recognition_result_stores_text() -> None:
    result = RecognitionResult(text="hello world")

    assert result.text == "hello world"