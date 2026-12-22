#!/usr/bin/env python3
"""Track job applications in a CSV: company, role, date, status."""
import csv
import sys
from pathlib import Path

FIELDS = ["company", "role", "date_applied", "status"]


def add_application(path: Path, company: str, role: str, date: str,
                    status: str = "applied") -> None:
    new_file = not path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow({"company": company, "role": role,
                         "date_applied": date, "status": status})


def list_applications(path: Path, status: str | None = None) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [r for r in rows if status is None or r["status"] == status]


if __name__ == "__main__":
    db = Path("applications.csv")
    if len(sys.argv) >= 5 and sys.argv[1] == "add":
        add_application(db, sys.argv[2], sys.argv[3], sys.argv[4],
                        sys.argv[5] if len(sys.argv) > 5 else "applied")
        print("Added.")
    else:
        for row in list_applications(db):
            print(f"{row['date_applied']}  {row['company']} — {row['role']} [{row['status']}]")
