"""Writes the running-late excuse for the make.fun bounty."""

import os
from pathlib import Path

# Champion (orthogonal rebuild): named second person, quoted verdict,
# computable number pair (6 seconds, 11 redos), concrete loss (the grade).
ENTRY = "Sorry, Grandma Rosa said my 6-second hug was \"a draft,\" made me redo it 11 times, and graded the final one a B-minus today."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
