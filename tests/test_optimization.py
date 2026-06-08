from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.evaluation import EvaluationVariant
from handwriting.models import RecognitionResult
from handwriting.optimization import (
    build_optimization_result,
    default_optimization_variants,
    optimization_result_to_markdown,
    score_text,
)


def test_default_optimization_variants_include_multiple_thresholds() -> None:
    variants = default_optimization_variants()

    assert [variant.name for variant in variants] == [
        "original",
        "grayscale",
        "threshold_160",
        "threshold_190",
        "threshold_220",
        "threshold_190_deskew",
        "threshold_220_deskew",
    ]


def test_score_text_prefers_readable_confident_text() -> None:
    good_score = score_text("This is readable text", confidence=90.0)
    noisy_score = score_text("@@@ ### ???", confidence=10.0)

    assert good_score > noisy_score


def test_build_optimization_result_selects_best_scored_case(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (20, 10), color="white").save(image_path)
    base_config = RecognitionConfig(ocr_backend="fake")
    weak_variant = EvaluationVariant(name="weak", preprocess_mode="none")
    strong_variant = EvaluationVariant(name="strong", preprocess_mode="grayscale")

    result = build_optimization_result(
        image_path,
        base_config,
        [
            (weak_variant, RecognitionResult(text="bad", confidence=10.0)),
            (
                strong_variant,
                RecognitionResult(text="clear readable output", confidence=90.0),
            ),
        ],
    )

    assert result.best_case.name == "strong"
    assert result.best_case.score > result.cases[0].score


def test_optimization_result_to_markdown_includes_best_text(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (20, 10), color="white").save(image_path)
    base_config = RecognitionConfig(ocr_backend="fake")
    variant = EvaluationVariant(name="original", preprocess_mode="none")
    result = build_optimization_result(
        image_path,
        base_config,
        [(variant, RecognitionResult(text="best text", confidence=80.0))],
    )

    markdown = optimization_result_to_markdown(result)

    assert "# OCR Optimization" in markdown
    assert "Best case: `original`" in markdown
    assert "```text\nbest text\n```" in markdown
