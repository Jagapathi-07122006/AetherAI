import pytest
from aetherai.core import validate_record, evaluate_response, generate_report


def sample():
    return {
        "prompt": "Explain photosynthesis",
        "response": "Plants use light energy during photosynthesis.",
        "criteria": [
            {"id": "light", "type": "contains", "value": "LIGHT"},
            {"id": "length", "type": "minimum_characters", "value": 20},
            {"id": "present", "type": "not_empty"}
        ]
    }


def test_valid_record():
    assert validate_record(sample()) == []


def test_contains_is_case_insensitive():
    result = evaluate_response(sample())
    assert result["results"][0]["passed"]


def test_minimum_characters():
    result = evaluate_response(sample())
    assert result["results"][1]["passed"]


def test_empty_response_fails_not_empty():
    record = sample()
    record["response"] = " "
    result = evaluate_response(record)
    assert not result["results"][2]["passed"]


def test_duplicate_criterion_id_rejected():
    record = sample()
    record["criteria"][1]["id"] = "light"
    assert any("duplicate" in error for error in validate_record(record))


def test_unsupported_check_rejected():
    record = sample()
    record["criteria"][0]["type"] = "semantic_truth"
    assert any("unsupported" in error for error in validate_record(record))


def test_score_is_completion_ratio():
    result = evaluate_response(sample())
    assert result["score"]["passed"] == 3
    assert result["score"]["completion_ratio"] == 1.0


def test_report_has_limitations():
    report = generate_report(sample())
    assert report["valid"]
    assert report["report"]["limitations"]
