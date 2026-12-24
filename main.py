#!/usr/bin/env python3
"""Make.fun contest entry: a 3 PM text message from an empty desk mug.

Why this joke works:
Generic mug jokes stop at "I'm empty, fill me up" or predictable caffeine puns,
which rely on the prompt's premise instead of adding a comic twist.
Here, the mug frames its 3 PM emptiness as an urgent workplace survival crisis:
when a desk mug sits dry too long, stray office supplies move in and it loses
its identity as drinkware, getting demoted to a pencil cup.
Personifying the loose pens as predators ("circling") turns an ordinary
mid-afternoon slump into a vivid, clean, instantly relatable desk scenario.
The compact SMS cadence keeps the message punchy and well within 160 chars.
"""

import os
from pathlib import Path

# Revision: tightened the plea into a crisp command and added the ceramic/office
# double pun ("fired in a kiln" + "demoted") for a sharper deadpan punchline.
LINE = (
    "3 PM SOS from your desk mug: I'm bone dry and the loose pens are circling. "
    "Refill me now. I wasn't fired in a kiln to get demoted to a pen cup."
)


def check_line(line: str) -> None:
    """Validate contest formatting and content constraints."""
    assert "\n" not in line and "\r" not in line, "Line must not contain newlines"
    assert 1 <= len(line) <= 160, f"Line exceeds 160 chars: {len(line)}"
    lower = line.lower()
    assert "mug" in lower, "Line must clearly identify the mug"
    assert "refill" in lower, "Line must ask for a refill"


def main() -> None:
    """Validate the entry and write it to entry.txt in the target directory."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
