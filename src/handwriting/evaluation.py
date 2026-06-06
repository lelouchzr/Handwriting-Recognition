from pathlib import Path
from typing import Literal, cast

from pydantic import BaseModel, Field

from handwriting.config import RecognitionConfig
from handwriting.models import DocumentRecognitionResult, RecognitionResult
from handwriting.report import build_recognition_report


class EvaluationVariant(BaseModel):
    name: str
    preprocess_mode: Literal["none", "grayscale", "threshold"]
    threshold: int | None = Field(default=None, ge=0, le=255)
    deskew: bool = False


class EvaluationCaseResult(BaseModel):
    name: str
    preprocess_mode: Literal["none", "grayscale", "threshold"]
    threshold: int | None = Field(default=None, ge=0, le=255)
    deskew: bool
    confidence: float | None = Field(default=None, ge=0, le=100)
    region_count: int = Field(ge=0)
    text_length: int = Field(ge=0)
    text: str


class EvaluationResult(BaseModel):
    input_path: str
    ocr_backend: Literal["fake", "tesseract"]
    cases: list[EvaluationCaseResult]


def default_evaluation_variants(threshold: int) -> list[EvaluationVariant]:
    return [
        EvaluationVariant(
            name="original",
            preprocess_mode="none",
            threshold=None,
            deskew=False,
        ),
        EvaluationVariant(
            name="grayscale",
            preprocess_mode="grayscale",
            threshold=None,
            deskew=False,
        ),
        EvaluationVariant(
            name=f"threshold_{threshold}",
            preprocess_mode="threshold",
            threshold=threshold,
            deskew=False,
        ),
        EvaluationVariant(
            name=f"threshold_{threshold}_deskew",
            preprocess_mode="threshold",
            threshold=threshold,
            deskew=True,
        ),
    ]


def build_evaluation_result(
    input_path: Path,
    base_config: RecognitionConfig,
    recognized_results: list[
        tuple[EvaluationVariant, RecognitionResult | DocumentRecognitionResult]
    ],
) -> EvaluationResult:
    cases = []
    for variant, result in recognized_results:
        config = base_config.model_copy(
            update={
                "preprocess_mode": variant.preprocess_mode,
                "deskew": variant.deskew,
                "threshold": variant.threshold
                if variant.threshold is not None
                else base_config.threshold,
            }
        )
        report = build_recognition_report(input_path, config, result)
        region_count = cast(int, report["region_count"])
        cases.append(
            EvaluationCaseResult(
                name=variant.name,
                preprocess_mode=variant.preprocess_mode,
                threshold=variant.threshold,
                deskew=variant.deskew,
                confidence=result.confidence,
                region_count=region_count,
                text_length=len(result.text),
                text=result.text,
            )
        )

    return EvaluationResult(
        input_path=str(input_path),
        ocr_backend=base_config.ocr_backend,
        cases=cases,
    )
