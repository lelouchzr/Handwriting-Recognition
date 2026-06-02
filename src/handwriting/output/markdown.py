from handwriting.models import RecognitionResult


def result_to_markdown(result: RecognitionResult) -> str:
    content = f"# Recognition Result\n\n{result.text}\n"
    if result.confidence is not None:
        content += f"\nConfidence: {result.confidence:.2f}%\n"

    return content
