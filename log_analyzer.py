#!/usr/bin/env python3
"""Count failed logins in a text log and flag IPs over a threshold."""
import re
import sys
from collections import Counter
from pathlib import Path

IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
FAIL_WORDS = ("failed", "failure", "invalid user", "authentication failure")


def analyze(text: str, threshold: int = 3) -> Counter:
    counts = Counter()
    for line in text.splitlines():
        if any(word in line.lower() for word in FAIL_WORDS):
            match = IP_RE.search(line)
            if match:
                counts[match.group(0)] += 1
    return Counter({ip: n for ip, n in counts.items() if n >= threshold})


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("examples/sample.log")
    flagged = analyze(path.read_text(errors="ignore"))
    if not flagged:
        print("No IPs over the failed-login threshold.")
    for ip, count in flagged.most_common():
        print(f"{ip}: {count} failed logins")
