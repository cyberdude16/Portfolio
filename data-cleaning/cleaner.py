"""
CSV Data Cleaner — normalizes messy spreadsheets into clean, de-duplicated data.

Dependency-free: uses only the Python standard library (csv + datetime).

Fixes applied:
    - Strips and collapses extra whitespace in every field.
    - Standardizes names to Title Case.
    - Lowercases and validates emails.
    - Normalizes phone numbers to digits (+ optional country prefix).
    - Parses dates (US/ISO/slash/dash formats) into YYYY-MM-DD.
    - Normalizes status values (active/inactive/paused/unknown).
    - Removes duplicate rows and rows missing key fields.
    - Writes a cleaning report (summary of what changed).

Usage:
    python cleaner.py customers_messy.csv --output customers_clean.csv
"""

import argparse
import csv
import re
import sys
from datetime import datetime

EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
PHONE_RE = re.compile(r"[^\d]")

DATE_FORMATS = [
    "%Y-%m-%d",
    "%m/%d/%Y",
    "%d/%m/%Y",
    "%Y/%m/%d",
    "%m-%d-%Y",
    "%d-%m-%Y",
    "%b %d, %Y",
]

STATUS_MAP = {
    "active": "active", "enabled": "active", "on": "active",
    "inactive": "inactive", "disabled": "inactive", "off": "inactive",
    "paused": "paused", "hold": "paused", "suspended": "paused",
}

KEY_FIELDS = ["full_name", "email"]


def clean_field(value: str) -> str:
    return " ".join(value.split())


def clean_name(value: str) -> str:
    return value.title()


def clean_email(value: str) -> str:
    value = value.strip().lower()
    return value if EMAIL_RE.match(value) else ""


def clean_phone(value: str) -> str:
    digits = PHONE_RE.sub("", value)
    if len(digits) == 10:
        return f"+1{digits}"
    if len(digits) == 11 and digits.startswith("1"):
        return f"+{digits}"
    return ""


def clean_date(value: str) -> str:
    value = clean_field(value)
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def clean_status(value: str) -> str:
    return STATUS_MAP.get(value.strip().lower(), "unknown")


def is_duplicate(record, seen: set) -> bool:
    key = tuple(record.get(f, "").lower() for f in KEY_FIELDS)
    if not any(key):
        return True
    if key in seen:
        return True
    seen.add(key)
    return False


def main():
    parser = argparse.ArgumentParser(description="Clean a messy CSV file.")
    parser.add_argument("input", help="Path to the messy CSV")
    parser.add_argument("--output", default="cleaned_output.csv", help="Output CSV path")
    args = parser.parse_args()

    with open(args.input, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
        headers = reader.fieldnames

    cleaned, seen, stats = [], set(), {"rows_in": len(rows), "rows_out": 0,
                                       "duplicates": 0, "missing_key": 0}

    for row in rows:
        row = {k: clean_field(v or "") for k, v in row.items()}
        row["full_name"] = clean_name(row.get("full_name", ""))
        row["email"] = clean_email(row.get("email", ""))
        row["phone"] = clean_phone(row.get("phone", ""))
        row["joined_date"] = clean_date(row.get("joined_date", ""))
        row["status"] = clean_status(row.get("status", ""))
        row["notes"] = clean_field(row.get("notes", ""))

        if not all(row.get(f) for f in KEY_FIELDS):
            stats["missing_key"] += 1
            continue
        if is_duplicate(row, seen):
            stats["duplicates"] += 1
            continue
        cleaned.append(row)

    with open(args.output, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=headers)
        writer.writeheader()
        writer.writerows(cleaned)

    stats["rows_out"] = len(cleaned)
    print("Cleaning report:")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    print(f"Output written to {args.output}")


if __name__ == "__main__":
    main()
