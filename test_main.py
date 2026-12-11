# SPDX-License-Identifier: MIT
import pathlib
import subprocess
import sys

import main as entry

LINE = entry.LINE


def test_gate_chars_and_single_line():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE


def test_moon_voice_and_eclipse_mechanism():
    low = LINE.lower()
    assert "your shadow" in low
    assert "paints me copper" in low
    assert "twice a year" in low
    assert "you call it" in low


def test_behavior_is_final_beat_no_tail():
    assert LINE.endswith("blood moon."), LINE
    assert "doomscrolling" not in LINE.lower(), "redo5 eclipse/doomscrolling cluster forbidden"
    assert "cover your sun" not in LINE.lower(), "redo5 setup forbidden"
    assert "retroreflector" not in LINE.lower(), "winner ronde1 farewell cluster forbidden"
    assert "leaving" not in LINE.lower()
    assert "tides" not in LINE.lower() and "seas" not in LINE.lower(), "redo4 tide cluster forbidden"
    assert LINE.count(".") == 1, "one spoken sentence, no headline fragments"


def test_program_writes_output_file():
    probe = pathlib.Path("/output/entry.txt")
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = probe.read_text(encoding="utf-8")
    assert got.strip() == LINE
    assert got.count(chr(10)) == 1 and got.endswith(chr(10))


if __name__ == "__main__":
    test_gate_chars_and_single_line()
    test_moon_voice_and_eclipse_mechanism()
    test_behavior_is_final_beat_no_tail()
    test_program_writes_output_file()
    print("all checks passed", len(LINE), "chars")
