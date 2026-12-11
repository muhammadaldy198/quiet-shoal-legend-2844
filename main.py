# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth.

Writes the survivor one-liner to /output/entry.txt. When Earth's own
shadow crosses the full Moon it turns copper-red, and Earth names that
sheepish naming act. Spoken pass: one breath, no fragment, and the
name Earth gives is the last word it hears.
"""
import pathlib

LINE = "Your shadow paints me copper twice a year, then you call it a blood moon."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    assert LINE.endswith("blood moon."), "earth's naming must be the final beat"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
