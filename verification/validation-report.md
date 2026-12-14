# Validation Report

This is a runbook, not a claim that checks have passed. Run from the project root:

```bash
python verification/readiness_audit.py
python verification/security_audit.py
PYTHONPATH=src pytest -q
opengap validate -d .
```

Record actual output before marking checks as passed. Local validation does not guarantee external passport approval.
