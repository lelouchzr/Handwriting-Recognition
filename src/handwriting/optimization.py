from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from handwriting.config import RecognitionConfig
from handwriting.evaluation import (
    EvaluationCaseResult,
    EvaluationResult,
    EvaluationVariant,
    build_evaluation_result,
)
from handwriting.models import DocumentRecognitionResult, RecognitionResult


class OptimizationCaseResult(EvaluationCaseResult):
    score: float


class OptimizationResult(BaseModel):
    input_path: str
    ocr_backend: Literal["fake", "tesseract"]
    best_case: OptimizationCaseResult
    cases: list[OptimizationCaseResult] = Field(min_length=1)


def default_optimization_variants() -> list[EvaluationVariant]:
    return [
        EvaluationVariant(name="original", preprocess_mode="none"),
        EvaluationVariant(name="grayscale", preprocess_mode="grayscale"),
        EvaluationVariant(
            name="threshold_160",
            preprocess_mode="threshold",
            threshold=160,
        ),
        EvaluationVariant(
            name="threshold_190",
            preprocess_mode="threshold",
            threshold=190,
        ),
        EvaluationVariant(
            name="threshold_220",
            preprocess_mode="threshold",
            threshold=220,
        ),
        EvaluationVariant(
            name="threshold_190_deskew",
            preprocess_mode="threshold",
            threshold=190,
            deskew=True,
        ),
        EvaluationVariant(
            name="threshold_220_deskew",
            preprocess_mode="threshold",
            threshold=220,
            deskew=True,
        ),
    ]


def optimization_config(
    base_config: RecognitionConfig,
    variant: EvaluationVariant,
) -> RecognitionConfig:
    return base_config.model_copy(
        update={
            "preprocess_mode": variant.preprocess_mode,
            "deskew": variant.deskew,
            "threshold": variant.threshold
            if variant.threshold is not None
            else base_config.threshold,
        }
    )


def build_optimization_result(
    input_path: Path,
    base_config: RecognitionConfig,
    recognized_results: list[
        tuple[EvaluationVariant, RecognitionResult | DocumentRecognitionResult]
    ],
) -> OptimizationResult:
    evaluation = build_evaluation_result(input_path, base_config, recognized_results)
    return optimize_evaluation(evaluation)


def optimize_evaluation(evaluation: EvaluationResult) -> OptimizationResult:
    cases = [
        OptimizationCaseResult(
            **case.model_dump(),
            score=score_text(case.text, case.confidence),
        )
        for case in evaluation.cases
    ]
    best_case = max(cases, key=lambda case: case.score)

    return OptimizationResult(
        input_path=evaluation.input_path,
        ocr_backend=evaluation.ocr_backend,
        best_case=best_case,
        cases=cases,
    )


def score_text(text: str, confidence: float | None) -> float:
    stripped_text = text.strip()
    if not stripped_text:
        return 0.0

    readable_ratio = count_readable_characters(stripped_text) / len(stripped_text)
    word_count = len(stripped_text.split())
    weird_ratio = count_weird_characters(stripped_text) / len(stripped_text)

    score = 0.0
    if confidence is not None:
        score += confidence * 2.0

    score += readable_ratio * 40.0
    score += min(word_count, 80) * 1.5
    score += min(len(stripped_text), 500) * 0.05
    score -= weird_ratio * 60.0

    return round(score, 2)


def count_readable_characters(text: str) -> int:
    return sum(1 for character in text if character.isalnum() or character.isspace())


def count_weird_characters(text: str) -> int:
    allowed_punctuation = set(".,;:!?'-\"()[]{}_/\\@#$%&*+=<>|`~^")
    return sum(
        1
        for character in text
        if not (
            character.isalnum()
            or character.isspace()
            or character in allowed_punctuation
        )
    )


def optimization_result_to_markdown(result: OptimizationResult) -> str:
    lines = [
        "# OCR Optimization",
        "",
        f"Input: `{result.input_path}`",
        f"Backend: `{result.ocr_backend}`",
        f"Best case: `{result.best_case.name}`",
        f"Best score: `{result.best_case.score:.2f}`",
        "",
        (
            "| Case | Score | Preprocess | Threshold | Deskew | Confidence | "
            "Regions | Text Length |"
        ),
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    for case in result.cases:
        lines.append(
            "| "
            f"{case.name} | "
            f"{case.score:.2f} | "
            f"{case.preprocess_mode} | "
            f"{format_optional_int(case.threshold)} | "
            f"{format_bool(case.deskew)} | "
            f"{format_confidence(case.confidence)} | "
            f"{case.region_count} | "
            f"{case.text_length} |"
        )

    lines.extend(
        [
            "",
            "## Best Text",
            "",
            "```text",
            result.best_case.text,
            "```",
        ]
    )

    return "\n".join(lines).rstrip() + "\n"


def format_optional_int(value: int | None) -> str:
    if value is None:
        return "-"
    return str(value)


def format_bool(value: bool) -> str:
    if value:
        return "yes"
    return "no"


def format_confidence(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.2f}%"
