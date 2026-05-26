from handwriting.models import RecognitionResult


def result_to_json(result: RecognitionResult) -> str:
    return result.model_dump_json(indent=2)