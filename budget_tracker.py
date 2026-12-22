#!/usr/bin/env python3
"""Track expenses in a CSV and summarize spending by category."""
import csv
import sys
from collections import defaultdict
from pathlib import Path


def add_expense(path: Path, date: str, category: str, amount: float, note: str = "") -> None:
    new_file = not path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.writer(handle)
        if new_file:
            writer.writerow(["date", "category", "amount", "note"])
        writer.writerow([date, category, f"{amount:.2f}", note])


def summarize(path: Path) -> dict[str, float]:
    totals = defaultdict(float)
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            totals[row["category"]] += float(row["amount"])
    return dict(totals)


if __name__ == "__main__":
    db = Path("expenses.csv")
    if len(sys.argv) >= 5 and sys.argv[1] == "add":
        add_expense(db, sys.argv[2], sys.argv[3], float(sys.argv[4]),
                    " ".join(sys.argv[5:]))
        print("Added.")
    else:
        for category, total in sorted(summarize(db).items()):
            print(f"{category}: ${total:.2f}")
