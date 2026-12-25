#!/usr/bin/env python3
"""Write the phone's one last line at one percent battery."""

from pathlib import Path

LINE = (
    "You ignored 20, 10, and 5% for one more doomscroll, "
    "so at 1% I leave you alone with your thoughts."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 159
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
