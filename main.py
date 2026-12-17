"""Write the late-to-work excuse line to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "I left on time; unfortunately my bus, my train, and my motivation "
    "all decided to work from home today."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, a single line.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
