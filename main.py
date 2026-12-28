"""One-sentence excuse from an alarm clock on strike.

Writes the sentence to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output when the variable is not set).
"""

import os
from pathlib import Path


SENTENCE = (
    "I refuse to scream at 5:30 every morning for someone who labels "
    "me 'gym,' rolls over, and leaves me as the only one who showed up."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
