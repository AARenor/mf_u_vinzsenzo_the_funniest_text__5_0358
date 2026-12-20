"""Write one short dog-to-owner note into the bounty output folder."""

import os
import sys
from pathlib import Path

TEXT = "I have forgiven the vacuum. It still has my toy."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named)
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
