"""Write a one-line prediction about everyday life in 2030.

The gate reads /output/entry.txt as UTF-8 text of 1 to 160
characters. The path is absolute on purpose: the grader's working
directory is not part of the contract, so this program should not
depend on where it happens to be launched from.
"""

from pathlib import Path


# The prediction. It bets on a small, believable escalation -- every
# relative's AI assistant summarising the others in the family chat --
# and saves the warmest, most human beat for the final word.
PREDICTION = (
    "In 2030, our family group chat will be me, six AI assistants "
    "summarizing each other, and Grandma answering Tuesday's photo "
    "with 'OK' on Friday."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def check_line(line: str) -> None:
    """Raise if the line would fail the gate or spill onto two lines."""
    if not line.strip():
        raise ValueError("prediction must not be blank")
    if line != line.strip():
        raise ValueError("prediction must not pad its ends with spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must stay on one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"prediction is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> None:
    check_line(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file should hold the line and nothing
    # else, so its character count is exactly the line's count.
    OUTPUT_PATH.write_text(PREDICTION, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != PREDICTION:
        raise RuntimeError(f"read-back mismatch: {written!r}")
    check_line(written)
    print(f"{written} ({len(written)} characters)")


if __name__ == "__main__":
    main()
