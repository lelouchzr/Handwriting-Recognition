from pathlib import Path

from PIL import Image

from handwriting.config import RecognitionConfig
from handwriting.evaluation import (
    EvaluationVariant,
    build_evaluation_result,
    default_evaluation_variants,
    evaluation_result_to_markdown,
)
from handwriting.models import RecognitionResult


def test_default_evaluation_variants_compare_common_preprocessing_modes() -> None:
    variants = default_evaluation_variants(threshold=190)

    assert [variant.name for variant in variants] == [
        "original",
        "grayscale",
        "threshold_190",
        "threshold_190_deskew",
    ]
    assert [variant.preprocess_mode for variant in variants] == [
        "none",
        "grayscale",
        "threshold",
        "threshold",
    ]
    assert variants[3].deskew is True


def test_build_evaluation_result_returns_comparable_cases(tmp_path: Path) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (20, 10), color="white").save(image_path)
    base_config = RecognitionConfig(ocr_backend="fake", threshold=190)
    variant = EvaluationVariant(
        name="threshold_190",
        preprocess_mode="threshold",
        threshold=190,
        deskew=False,
    )

    evaluation = build_evaluation_result(
        image_path,
        base_config,
        [(variant, RecognitionResult(text="hello", confidence=90.0))],
    )

    assert evaluation.input_path == str(image_path)
    assert evaluation.ocr_backend == "fake"
    assert len(evaluation.cases) == 1
    assert evaluation.cases[0].name == "threshold_190"
    assert evaluation.cases[0].confidence == 90.0
    assert evaluation.cases[0].region_count == 0
    assert evaluation.cases[0].text_length == 5
    assert evaluation.cases[0].text == "hello"


def test_evaluation_result_to_markdown_returns_table_and_text_outputs(
    tmp_path: Path,
) -> None:
    image_path = tmp_path / "note.png"
    Image.new("RGB", (20, 10), color="white").save(image_path)
    base_config = RecognitionConfig(ocr_backend="fake", threshold=190)
    variant = EvaluationVariant(
        name="threshold_190",
        preprocess_mode="threshold",
        threshold=190,
        deskew=True,
    )
    evaluation = build_evaluation_result(
        image_path,
        base_config,
        [(variant, RecognitionResult(text="hello", confidence=90.0))],
    )

    markdown = evaluation_result_to_markdown(evaluation)

    assert "# OCR Evaluation" in markdown
    assert "| threshold_190 | threshold | 190 | yes | 90.00% | 0 | 5 |" in markdown
    assert "```text\nhello\n```" in markdown
