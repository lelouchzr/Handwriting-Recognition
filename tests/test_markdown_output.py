from handwriting.models import RecognitionResult
from handwriting.output.markdown import result_to_markdown


def test_result_to_markdown_exports_recognition_result() -> None:
    result = RecognitionResult(text="hello world")

    exported = result_to_markdown(result)

    assert exported == "# Recognition Result\n\nhello world\n"
