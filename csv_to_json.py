"""Experiment 9: Read CSV data and convert it to JSON."""
import csv
import json
from pathlib import Path

INPUT_FILE = Path(__file__).with_name("students.csv")
OUTPUT_FILE = Path(__file__).with_name("students.json")


def convert_csv_to_json():
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    with OUTPUT_FILE.open("w", encoding="utf-8") as json_file:
        json.dump(rows, json_file, indent=4)

    print(f"Converted {len(rows)} records.")
    print(f"JSON saved to {OUTPUT_FILE.name}")


if __name__ == "__main__":
    convert_csv_to_json()
