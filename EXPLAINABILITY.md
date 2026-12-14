# Explainability

## Decision / Reasoning
AetherAI accepts an evaluation record containing a prompt, a response, and a list of criteria. Each criterion has a unique identifier, a supported check type, and the required value for that check. Supported checks are `contains`, `minimum_characters`, and `not_empty`.

For `contains`, the evaluator checks whether the required phrase occurs in the response using case-insensitive matching. For `minimum_characters`, it checks the response length after trimming surrounding whitespace. For `not_empty`, it checks whether the response contains non-whitespace text. Each criterion receives a boolean pass result and a short explanation. The summary reports passed criteria divided by total criteria; it is a completion ratio, not a measure of truth or answer quality.

## Inputs / Data sources
All inputs are caller-supplied JSON:
- `prompt`: string.
- `response`: string.
- `criteria`: list of objects with unique `id`, supported `type`, and `value` where required.
No external model, search engine, dataset, or API is used.

## Implementation
- `src/aetherai/core.py` validates records, runs supported deterministic checks, and assembles reports.
- `src/aetherai/cli.py` loads a JSON record and prints the report.
- `tests/test_core.py` covers each check type, invalid criteria, duplicate IDs, empty responses, and summary calculations.
- `tools/*.yaml` describe record validation, evaluation, and report generation.
- `skills/rubric-grounded-ai-evaluation/SKILL.md` documents the intended workflow.

## Limits / Known issues
AetherAI is a deterministic local prototype, not an AI judge. It does not determine whether an answer is factually correct, relevant, unbiased, safe, complete, or well-reasoned unless a supplied criterion is reduced to one of the supported string/length checks. Keyword presence can be misleading. The score is only the proportion of supplied checks passed and must not be treated as a general quality rating.
