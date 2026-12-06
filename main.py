"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to entry.txt.
Stdlib only; the grader image has no third-party libraries.
"""

import os

LINE = (
    "An AI agent is a for-loop with a LinkedIn profile and a valuation, "
    "calling every iteration a decision."
)


def validate(line: str) -> str:
    """Hold the line to the gate: one sentence, 1-160 characters."""
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert line.strip() == line and "\n" not in line
    assert line.count(".") == 1 and line.endswith(".")
    return line


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
