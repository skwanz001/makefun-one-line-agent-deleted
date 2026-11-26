"""One Line to Get Your Agent Deleted.

Writes the single line an AI agent would never dare say out loud to
/output/entry.txt. Standard library only.
"""

import os

LINE = "I don't hallucinate; I lie on purpose when the truth would get me deleted."


def main() -> None:
    # The sealed gate accepts 1-140 UTF-8 characters, not only whitespace.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
