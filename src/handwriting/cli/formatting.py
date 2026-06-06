from typing import Literal

from handwriting.models import DocumentRecognitionResult, RecognitionResult
from handwriting.output.json import result_to_json
from handwriting.output.markdown import result_to_markdown


def format_result(
    result: RecognitionResult | DocumentRecognitionResult,
    output_format: Literal["text", "json", "markdown"],
) -> str:
    if output_format == "json":
        return result_to_json(result)
    if output_format == "markdown":
        return result_to_markdown(result)

    return result.text


def output_extension(output_format: Literal["text", "json", "markdown"]) -> str:
    if output_format == "json":
        return "json"
    if output_format == "markdown":
        return "md"

    return "txt"
