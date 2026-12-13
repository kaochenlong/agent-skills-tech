"""從課堂的「時間 層級 訊息」log 取出告警數與第一筆錯誤。"""

import argparse
import json
from pathlib import Path


def summarize(path):
    warning_count = 0
    error_count = 0
    first_error_at = first_error_line = evidence = None

    with path.open(encoding="utf-8") as log:
        for line_number, line in enumerate(log, start=1):
            parts = line.split(maxsplit=2)
            if len(parts) != 3:
                continue
            timestamp, level, message = parts
            if level == "WARN":
                warning_count += 1
            elif level == "ERROR":
                error_count += 1
                if first_error_line is None:
                    first_error_line = line_number
                    first_error_at = timestamp
                    evidence = message.rstrip("\r\n")

    return {
        "warning_count": warning_count,
        "error_count": error_count,
        "first_error_line": first_error_line,
        "first_error_at": first_error_at,
        "evidence": evidence,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log_file", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.log_file)))
