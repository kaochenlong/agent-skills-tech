"""檢查 log 排查回覆的 JSON 格式與規則，不含任何標準答案。

結束碼：0 通過、1 沒有通過、2 參數錯誤、3 找不到檔案。
"""

import argparse
import json
import sys
from pathlib import Path

FIELDS = {
    "warning_count": (int,),
    "error_count": (int,),
    "first_error_line": (int, type(None)),
    "first_error_at": (str, type(None)),
    "evidence": (str, type(None)),
    "category": (str,),
    "next_check": (str,),
    "missing_data": (str,),
}
CATEGORIES = ("connection_timeout", "resource_exhaustion", "configuration_error", "unknown")
FIRST_ERROR_FIELDS = ("first_error_line", "first_error_at", "evidence")


def check(report):
    if not isinstance(report, dict):
        return ["內容要是一個 JSON 物件"]

    problems = []
    for field, types in FIELDS.items():
        if field not in report:
            problems.append(f"缺少欄位 {field}")
        elif type(report[field]) not in types:
            problems.append(f"{field} 的型別不對")
    for field in sorted(report.keys() - FIELDS.keys()):
        problems.append(f"多出欄位 {field}")
    if problems:
        return problems

    if report["category"] not in CATEGORIES:
        problems.append(f"category 要是 {'、'.join(CATEGORIES)} 其中之一")
    if report["error_count"] == 0:
        if any(report[field] is not None for field in FIRST_ERROR_FIELDS):
            problems.append("error_count 是 0，first_error_line、first_error_at、evidence 都要是 null")
        if report["category"] != "unknown":
            problems.append("error_count 是 0，category 要是 unknown")
    elif any(report[field] is None for field in FIRST_ERROR_FIELDS):
        problems.append("有 ERROR 時，first_error_line、first_error_at、evidence 都要有值")
    for field in ("next_check", "missing_data"):
        if not report[field].strip():
            problems.append(f"{field} 要填寫")
    return problems


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="例子：python3 validate_report.py artifacts/latest-report.json",
    )
    parser.add_argument("report", type=Path, help="存著排查回覆的 JSON 檔")
    args = parser.parse_args()

    try:
        text = args.report.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        print(f"找不到檔案：{args.report}。請先把排查回覆的 JSON 存成這個檔案。", file=sys.stderr)
        return 3

    try:
        report = json.loads(text)
    except ValueError:
        problems = ["不是有效的 JSON。檔案裡只放一個 JSON 物件，不要加程式碼區塊或說明文字"]
    else:
        problems = check(report)

    print(json.dumps({"valid": not problems, "problems": problems}, ensure_ascii=False))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
