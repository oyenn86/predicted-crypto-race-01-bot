"""make.fun sandbox entrypoint: copy PREDICTED.json to /output.

The grader runs this with no network and no secrets, twice, and expects
byte-identical output, so this does exactly one deterministic copy.
"""

import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "PREDICTED.json"
    dst = Path("/output/PREDICTED.json")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
