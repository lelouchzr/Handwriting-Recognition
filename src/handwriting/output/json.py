from handwriting.models import DocumentRecognitionResult, RecognitionResult


def result_to_json(result: RecognitionResult | DocumentRecognitionResult) -> str:
    return result.model_dump_json(indent=2)
