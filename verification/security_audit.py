from pathlib import Path
import re
roots = [Path("src"), Path("tests"), Path("tools"), Path("skills")]
patterns = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)\b(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{8,}"),
]
findings = []
for root in roots:
    if root.exists():
        for path in root.rglob("*"):
            if path.is_file():
                try:
                    content = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                if any(pattern.search(content) for pattern in patterns):
                    findings.append(str(path))
print({"findings": findings, "passed": not findings})
raise SystemExit(bool(findings))
