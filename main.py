# SPDX-License-Identifier: MIT
"""Still Plugged In: copy the bundled entry image to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    assert 0 < target.stat().st_size <= 1_048_576


if __name__ == "__main__":
    main()
