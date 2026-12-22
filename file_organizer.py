#!/usr/bin/env python3
"""Plan how to organize a folder by file type. Dry-run by default:
it prints the moves it would make and changes nothing unless --apply."""
import sys
from pathlib import Path

GROUPS = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".md"},
    "audio": {".mp3", ".wav", ".m4a"},
    "video": {".mp4", ".mov", ".mkv"},
    "archives": {".zip", ".tar", ".gz"},
}


def plan(folder: Path) -> list[tuple[Path, Path]]:
    moves = []
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        group = next((g for g, exts in GROUPS.items()
                      if item.suffix.lower() in exts), "other")
        moves.append((item, folder / group / item.name))
    return moves


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    apply = "--apply" in sys.argv
    for src, dst in plan(folder):
        print(f"{src.name} -> {dst.parent.name}/")
        if apply:
            dst.parent.mkdir(exist_ok=True)
            src.rename(dst)
    print("Applied." if apply else "Dry run only. Add --apply to move files.")
