"""列出 skill 資料夾裡每個檔案的 SHA-256，或拿來跟審查時存下的清單比對。"""

import argparse
import hashlib
import sys
from pathlib import Path


def build_manifest(skill_dir):
    entries = {}
    for path in sorted(skill_dir.rglob("*")):
        if path.is_file():
            relative = path.relative_to(skill_dir).as_posix()
            entries[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return entries


def format_manifest(entries):
    lines = [f"{digest}  {relative}" for relative, digest in entries.items()]
    summary = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    return "\n".join(lines + [f"summary {summary}"]) + "\n"


def parse_manifest(text):
    entries = {}
    for line in text.splitlines():
        if line and not line.startswith("summary "):
            digest, relative = line.split("  ", 1)
            entries[relative] = digest
    return entries


def compare(reviewed, current):
    differences = []
    for relative in sorted(reviewed.keys() | current.keys()):
        if relative not in current:
            differences.append(f"少了 {relative}")
        elif relative not in reviewed:
            differences.append(f"多了 {relative}")
        elif reviewed[relative] != current[relative]:
            differences.append(f"內容不同 {relative}")
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", type=Path)
    parser.add_argument("--save", type=Path, help="把清單存成檔案")
    parser.add_argument("--compare", type=Path, help="跟審查時存下的清單比對")
    args = parser.parse_args()

    if not (args.skill_dir / "SKILL.md").is_file():
        parser.error(f"{args.skill_dir} 裡沒有 SKILL.md")

    entries = build_manifest(args.skill_dir)

    if args.compare:
        differences = compare(parse_manifest(args.compare.read_text(encoding="utf-8")), entries)
        for difference in differences:
            print(difference)
        print("跟審查時的清單一致" if not differences else f"有 {len(differences)} 處不同，先重新審查再安裝")
        return 1 if differences else 0

    text = format_manifest(entries)
    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
