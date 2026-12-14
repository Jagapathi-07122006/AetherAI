# AetherAI

A deterministic evaluator for user-supplied AI prompt-response pairs and explicit rubrics.

## Features
- Validate prompt, response, and criteria.
- Check required phrases, minimum character counts, and non-empty responses.
- Report per-criterion pass/fail results.
- Calculate a transparent completion ratio.

## Example input
```json
{
  "prompt": "Explain photosynthesis",
  "response": "Photosynthesis is the process by which plants convert light energy into chemical energy.",
  "criteria": [
    {"id": "mentions_light", "type": "contains", "value": "light"},
    {"id": "minimum_length", "type": "minimum_characters", "value": 40},
    {"id": "has_response", "type": "not_empty"}
  ]
}
```

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m aetherai.cli examples/evaluation.json
```

## Scope
AetherAI applies simple deterministic checks. It does not use an LLM or verify factual correctness.
