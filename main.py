"""Vibe Check entry: one line naming the vibe our own codebase gives off.

The line is anchored in a real codebase of ours: the news-image-20261204
front-page generator (~/workspace/makefun/news-image-20261204/main.py).
Verified facts it cites, all from that entry's own record:
  - it drew about one scene (a parliament sketch) plus two bar charts;
  - its entry.png was 41,072 bytes;
  - it filed that as the whole world for December 4th;
  - the judges ranked it 21,174th of 21,294.
The program writes the line, and only the line, to /output/entry.txt.
"""

import os

LINE = (
    "My front-page generator drew one parliament sketch, two bar charts "
    "and a 41KB shrug, then filed it as the entire world for December 4th "
    "\u2014 and the judges agreed, ranking it 21,174th of 21,294."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"


def validate(line: str) -> None:
    """Gate checks mirroring the sealed scorer plus our own line gates."""
    assert 1 <= len(line) <= 199, f"line must be 1-199 chars, got {len(line)}"
    assert line.strip() == line and line.strip(), "no padding or whitespace-only"
    assert "\n" not in line, "must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    # Names the real codebase/artifact, not a generic mood.
    assert "front-page generator" in line, "must name the codebase"
    # Concrete numbers only that codebase would have.
    assert "41KB" in line and "21,174th" in line and "21,294" in line
    assert "December 4th" in line, "must anchor the news day"
    # Last beat is a reversal: the judges agree with the shrug.
    assert line.endswith("21,174th of 21,294."), "punchline must land on the rank"


def write_entry(line: str) -> str:
    """Write the line to the output file; never touch the output dir itself."""
    validate(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
