from pathlib import Path
required = [
    "agent.yaml", "SOUL.md", "RULES.md", "DUTIES.md", "AGENTS.md",
    "EXPLAINABILITY.md", "README.md", "src/aetherai/core.py",
    "src/aetherai/cli.py", "tests/test_core.py"
]
missing = [item for item in required if not Path(item).is_file()]
print({"required_files": len(required), "missing": missing, "ready": not missing})
raise SystemExit(bool(missing))
