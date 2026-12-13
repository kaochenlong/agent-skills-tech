"""列出 skill 目錄底下每個 skill 的名稱、描述與描述字數。

只處理 name 與 description 各寫在一行的 frontmatter。
"""

import argparse
from pathlib import Path


def read_frontmatter(skill_file):
    lines = skill_file.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, separator, value = line.partition(":")
        if separator and key.strip() in ("name", "description"):
            fields[key.strip()] = value.strip()
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dirs", nargs="+", type=Path, help="放 skill 資料夾的目錄，例如 .agents/skills")
    args = parser.parse_args()

    for skill_dir in args.skill_dirs:
        for skill_file in sorted(skill_dir.glob("*/SKILL.md")):
            fields = read_frontmatter(skill_file)
            name = fields.get("name", "（沒有 name）")
            description = fields.get("description", "")
            print(f"{name}（{len(description)} 字）")
            print(f"  {description or '（沒有 description）'}")
            print(f"  {skill_file}")


if __name__ == "__main__":
    main()
