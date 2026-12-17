"""Write a single, private Mookie to Uncle Tony handoff using Python 3."""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

def save(root, day, data):
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or any((p / ".git").exists() for p in [root, *root.parents]):
        raise ValueError("Choose an existing private vault outside Git")
    stamp = date.fromisoformat(day).isoformat()
    if not isinstance(data, dict):
        raise ValueError("Expected an object")
    for key in ("words", "observation", "desire", "agreement", "tension", "question"):
        if key in ("tension", "question") and key not in data:
            continue
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("Missing text for " + key)
    folder = root / "08 Integrity"
    if folder.is_symlink() or (folder / ".git").exists():
        raise ValueError("Use a private local directory")
    folder.mkdir(mode=0o700, exist_ok=True)
    target = folder / (stamp + " Integrity review.md")
    lines = ["# " + stamp + " · Mookie and Uncle Tony", "Private reflection", "## Mookie hears",
             "> " + data["words"].replace("\n", "\n> "), data["observation"],
             "## What I want", data["desire"], "## What is agreed", data["agreement"],
             "## Uncle Tony · Integrity check", data.get("tension", "What am I assuming?"),
             data.get("question", "What can I offer freely even if the answer is no?"),
             "## My reply", "Leave open until I choose."]
    with target.open("x", encoding="utf-8") as f:
        f.write("\n\n".join(lines) + "\n")
    return target

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault")
    parser.add_argument("day")
    args = parser.parse_args()
    try:
        print(save(args.vault, args.day, json.load(sys.stdin)))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
