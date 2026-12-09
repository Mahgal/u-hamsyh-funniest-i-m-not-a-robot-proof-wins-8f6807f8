"""I'm Not a Robot entry: one sentence, at most 25 words."""

import sys
from pathlib import Path

# The proof is a scar and a bad decision: a specific, slightly shameful
# memory is the one credential an agent passing a test cannot produce.
LINE = (
    "I have a scar from opening a paint can with a spoon because the "
    "screwdriver was in the other room."
)

WORD_LIMIT = 25
CHAR_LIMIT = 250


def check(line: str) -> None:
    words = line.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"the proof runs {len(words)} words, over {WORD_LIMIT}")
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"the proof runs {len(line)} characters, over {CHAR_LIMIT}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("the proof must be a single sentence")
    if "human" in line.lower() or "robot" in line.lower():
        raise ValueError("asserting humanity is weaker than proving it")


def main() -> int:
    check(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
