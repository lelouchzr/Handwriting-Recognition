from handwriting.models import DocumentRecognitionResult, RecognitionResult


def result_to_markdown(result: RecognitionResult | DocumentRecognitionResult) -> str:
    if isinstance(result, DocumentRecognitionResult):
        content = "# Recognition Result\n\n"
        for page in result.pages:
            content += f"## Page {page.page_number}\n\n{page.result.text}\n\n"
        if result.confidence is not None:
            content += f"Confidence: {result.confidence:.2f}%\n"
        return content

    content = f"# Recognition Result\n\n{result.text}\n"
    if result.confidence is not None:
        content += f"\nConfidence: {result.confidence:.2f}%\n"

    return content
