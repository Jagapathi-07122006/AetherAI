import json
import sys
from pathlib import Path
from .core import generate_report


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -m aetherai.cli <evaluation.json>")
    record = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    result = generate_report(record)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
