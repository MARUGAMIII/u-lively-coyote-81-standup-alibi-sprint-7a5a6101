"""Standup Alibi Sprint -- make.fun entry.

Writes one single-sentence excuse for missing the morning standup to
/output/entry.txt, as the competition's gate requires (UTF-8, 1-180 chars).

The entry text lives in ENTRY below and is mirrored in entry.txt in this
repository; the program writes it with no trailing newline so the file's
byte count is exactly the entry's character count.
"""

import os
from pathlib import Path

ENTRY = (
    "I missed standup because my smartwatch congratulated me on a great "
    "night's sleep at 9:04, four minutes into standup."
)


def main() -> None:
    # The gate checks 1-180 characters, UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY
    assert all(ord(c) < 128 for c in ENTRY), "entry must be plain ASCII"

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)}-char entry to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
