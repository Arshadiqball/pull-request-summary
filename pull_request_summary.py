"""Summarize a pull request diff."""
from __future__ import annotations

def summary(diff: str) -> dict:
    files = []
    added = 0
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            files.append(line[6:])
        elif line.startswith("+") and not line.startswith("+++"):
            added += 1
    if not files:
        raise ValueError("diff lists no files")
    tests = [name for name in files if name.startswith("test_") or "/test_" in name]
    plan = [f"Run python {name}" for name in tests] or ["Run the existing test suite."]
    return {
        "files": files,
        "summary": f"{len(files)} file(s) changed, {added} line(s) added.",
        "test_plan": plan,
    }

def main() -> None:
    print(summary("+++ b/app.py\n+x = 1\n")["summary"])

if __name__ == "__main__":
    main()
