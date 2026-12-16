#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack: writes the recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """THE 2 AM CRISPY RICE PANCAKE

Exactly 3 ingredients:
1. 1 cup cold leftover rice
2. 1 egg
3. 1 tablespoon chili crisp, with its oil

Spoon the chili oil into a small nonstick pan on medium-high. Press the rice in flat and don't touch it for 3 minutes, until the bottom is golden and crackly. Crack the egg on top, cover 2 minutes: white set, yolk still runny. Spoon the chili crisp over all of it. Eat from the pan — shattering rice, rich yolk, slow heat. One pan, one spoon, five minutes, back to bed.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 600, len(text.strip())
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == text
    print(f"wrote {target} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
