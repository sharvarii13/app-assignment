"""Experiment 8: Count lines and copy the first two lines to a new file."""
from pathlib import Path

INPUT_FILE = Path(__file__).with_name("input.txt")
OUTPUT_FILE = Path(__file__).with_name("first_two_lines.txt")


def process_file():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    lines = INPUT_FILE.read_text(encoding="utf-8").splitlines(keepends=True)
    first_two = lines[:2]
    OUTPUT_FILE.write_text("".join(first_two), encoding="utf-8")

    print("Total number of lines:", len(lines))
    print("First two lines:")
    print("".join(first_two), end="")
    print(f"\nExtracted data written to: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    process_file()
