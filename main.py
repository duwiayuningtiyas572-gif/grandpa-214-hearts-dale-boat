"""Write one grandpa one-liner to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Your cousin taught me to tap the little heart, so I've liked 214 "
    "photos of a stranger's boat, and Dale says I'm his best man."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
