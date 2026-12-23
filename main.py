"""Entry program: writes the final 1024x1024 image to /output/entry.png.

The picture: a chubby orange tabby on a kitchen table, both front paws
raised in a "wasn't me" surrender, one paw dipped in coffee, beside a
toppled red mug and a spill dripping off the table edge. It was selected
through a blind pairwise judging process (3 concepts, decoy benchmarks,
then 5 mutation variants) against the contest's published judge criteria:
on-subject, instant story, innocence-selling expression, clean square
composition, and craft. The image ships in this repository as entry.png;
this program copies it to the gate's output path, fully offline.
"""

import os
import shutil
import sys

# The grader runs python3 -P -s, so this file's folder is not on sys.path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # Gate self-check: whole PNG, 1024x1024, at most 1 MiB. Fail loudly
    # here rather than shipping an image the scorer would mark invalid.
    with open(source, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")
    if os.path.getsize(source) > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
