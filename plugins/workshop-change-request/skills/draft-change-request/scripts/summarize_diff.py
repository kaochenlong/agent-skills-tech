"""從 unified diff 列出異動的檔案、狀態與增刪行數。"""

import argparse
import json
from pathlib import Path


def strip_prefix(path):
    return path[2:] if path.startswith("b/") else path


def summarize(path):
    files = []
    current = None
    in_hunk = False

    with path.open(encoding="utf-8") as diff:
        for line in diff:
            if line.startswith("diff --git "):
                current = {
                    "path": strip_prefix(line.split()[-1]),
                    "status": "modified",
                    "added": 0,
                    "removed": 0,
                }
                files.append(current)
                in_hunk = False
            elif current is None:
                continue
            elif line.startswith("@@"):
                in_hunk = True
            elif not in_hunk:
                if line.startswith("new file mode"):
                    current["status"] = "added"
                elif line.startswith("deleted file mode"):
                    current["status"] = "deleted"
            elif line.startswith("+"):
                current["added"] += 1
            elif line.startswith("-"):
                current["removed"] += 1

    return {"file_count": len(files), "files": files}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diff_file", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.diff_file), indent=2))
