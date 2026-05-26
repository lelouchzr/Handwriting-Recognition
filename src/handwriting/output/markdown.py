from handwriting.models import RecognitionResult


def result_to_markdown(result: RecognitionResult) -> str:
    return f"# Recognition Result\n\n{result.text}\n"
