"""Summarize supplier performance on purchase lines due through a cutoff."""
import argparse
import csv
import json
from datetime import date
from pathlib import Path


def scorecard(lines, cutoff):
    reader = csv.DictReader(lines)
    fields = ["line_id", "supplier", "promised", "received"]
    if sorted(reader.fieldnames or []) != sorted(fields):
        raise ValueError("required columns: " + ", ".join(fields))
    seen = set()
    suppliers = {}
    for row in reader:
        try:
            if None in row or None in row.values():
                raise ValueError("wrong column count")
            key, supplier, promised, received = (row[k].strip() for k in fields)
            if not key or not supplier or key in seen:
                raise ValueError("missing identifier or duplicate line_id")
            due = date.fromisoformat(promised)
            arrival = date.fromisoformat(received) if received else None
        except ValueError as exc:
            raise ValueError(f"row ending at line {reader.line_num}: {exc}") from exc
        seen.add(key)
        if due > cutoff:
            continue
        counts = suppliers.setdefault(supplier, dict(on_time=0, late=0, open=0))
        if arrival is None or arrival > cutoff:
            counts["open"] += 1
        elif arrival <= due:
            counts["on_time"] += 1
        else:
            counts["late"] += 1
    for counts in suppliers.values():
        counts["due_lines"] = sum(counts.values())
        counts["on_time_pct"] = round(100 * counts["on_time"] / counts["due_lines"], 2)
    return suppliers


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--as-of", required=True, type=date.fromisoformat)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as source:
            print(json.dumps(scorecard(source, args.as_of), indent=2, sort_keys=True))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
