#!/usr/bin/env python3
"""Print a file's SHA-256 hash, or check it against an expected hash."""
import hashlib
import sys
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 file_hash_checker.py FILE [EXPECTED_SHA256]")
    actual = sha256_of(Path(sys.argv[1]))
    print(actual)
    if len(sys.argv) > 2:
        print("MATCH" if actual.lower() == sys.argv[2].lower() else "NO MATCH")
