SUPPORTED_TYPES = {"contains", "minimum_characters", "not_empty"}


def validate_record(record):
    errors = []
    if not isinstance(record, dict):
        return ["evaluation record must be an object"]
    if not isinstance(record.get("prompt"), str) or not record["prompt"].strip():
        errors.append("prompt must be a non-empty string")
    if not isinstance(record.get("response"), str):
        errors.append("response must be a string")
    criteria = record.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        errors.append("criteria must be a non-empty list")
        return errors
    seen = set()
    for index, criterion in enumerate(criteria):
        if not isinstance(criterion, dict):
            errors.append(f"criterion at index {index} must be an object")
            continue
        criterion_id = criterion.get("id")
        if not isinstance(criterion_id, str) or not criterion_id.strip():
            errors.append(f"criterion at index {index} has an invalid id")
        elif criterion_id in seen:
            errors.append(f"duplicate criterion id: {criterion_id}")
        else:
            seen.add(criterion_id)
        check_type = criterion.get("type")
        if check_type not in SUPPORTED_TYPES:
            errors.append(f"criterion at index {index} has an unsupported type")
            continue
        value = criterion.get("value")
        if check_type == "contains" and (not isinstance(value, str) or not value):
            errors.append(f"criterion {criterion_id} requires a non-empty string value")
        if check_type == "minimum_characters" and (
            isinstance(value, bool) or not isinstance(value, int) or value < 0
        ):
            errors.append(f"criterion {criterion_id} requires a non-negative integer value")
    return errors


def evaluate_response(record):
    errors = validate_record(record)
    if errors:
        return {"valid": False, "errors": errors, "results": [], "score": None}
    response = record["response"]
    results = []
    for criterion in record["criteria"]:
        check_type = criterion["type"]
        value = criterion.get("value")
        if check_type == "contains":
            passed = value.casefold() in response.casefold()
            explanation = "Required phrase was found." if passed else "Required phrase was not found."
        elif check_type == "minimum_characters":
            passed = len(response.strip()) >= value
            explanation = (
                f"Response has at least {value} characters."
                if passed else f"Response has fewer than {value} characters."
            )
        else:
            passed = bool(response.strip())
            explanation = "Response is non-empty." if passed else "Response is empty."
        results.append({
            "criterion_id": criterion["id"],
            "type": check_type,
            "passed": passed,
            "explanation": explanation,
        })
    passed_count = sum(1 for result in results if result["passed"])
    total = len(results)
    return {
        "valid": True,
        "errors": [],
        "results": results,
        "score": {
            "passed": passed_count,
            "total": total,
            "completion_ratio": passed_count / total,
            "meaning": "Proportion of supplied deterministic checks passed; not a general quality score."
        }
    }


def generate_report(record):
    evaluation = evaluate_response(record)
    if not evaluation["valid"]:
        return {"valid": False, "errors": evaluation["errors"], "report": None}
    return {
        "valid": True,
        "errors": [],
        "report": {
            "prompt": record["prompt"],
            "criterion_results": evaluation["results"],
            "score": evaluation["score"],
            "limitations": [
                "Checks are deterministic and limited to the supplied rubric.",
                "The report does not verify factual correctness or safety.",
                "Phrase matching does not establish that a concept is explained correctly."
            ]
        }
    }
