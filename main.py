"""Deterministic entrypoint for news-image-20261206."""

import os
import shutil
from pathlib import Path


def main() -> None:
    """Copy the pre-rendered entry.png to /output/entry.png deterministically."""
    repo_root = Path(__file__).resolve().parent
    src = repo_root / "entry.png"
    dst = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
