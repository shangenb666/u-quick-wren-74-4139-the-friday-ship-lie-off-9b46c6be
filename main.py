"""Write the entry line for make.fun's "The Friday Ship Lie-Off" bounty.

The most convincing Friday lie is not "it works" but a small piece of
time travel: it is 4:57 p.m., the deploy is small, the tests are green,
and the person who will deal with the fallout is Monday-me — a
different person entirely. The exact minute, the green tests, and the
renaming of Monday-you as a stranger are what make the lie believable
enough to click merge. The lie is told in the first person, not
reported about someone else, because the judge is scoring how
convincing it sounds coming out of your own mouth at 4:57 p.m. The program writes the line to entry.txt under
the output directory and nothing else, so two runs leave byte-identical
files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "It's 4:57 p.m. on a Friday. This deploy is small, the tests are green, and if it breaks, Monday-me is a different person."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 140:
        sys.exit("line must be 1 to 140 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
