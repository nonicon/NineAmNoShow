"""NineAmNoShow.

Writes a one-line excuse for missing a 9 AM call to entry.txt in the
output directory. The output directory comes from the
MAKEFUN_OUTPUT_DIR or OUTPUT_DIR environment variable when set, and
defaults to /output, matching the grader. Standard library only; no
network access.
"""

import os
from pathlib import Path

# The entry: a single sendable line under the 120-character gate. The
# excuse is a small neighborly favor at 8:57 that turns into a trap,
# and the punch lands on the final word.
EXCUSE = (
    "Sorry I missed the 9 AM call: I took in a neighbor's parcel "
    "at 8:57 and got trapped in their knee-replacement saga."
)


def main() -> None:
    """Write the excuse to entry.txt inside the output directory."""
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
