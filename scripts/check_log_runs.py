"""比對在 Codex App 對話中存下的 log 排查 JSON 與題目答案。"""

import argparse
import json
from pathlib import Path


EXPECTED = {
    "warning_count": 1,
    "error_count": 2,
    "first_error_line": 3,
    "first_error_at": "2026-11-30T09:05:03+08:00",
    "evidence": "order-db connection timed out",
    "category": "connection_timeout",
}
FREE_TEXT_FIELDS = ("next_check", "missing_data")


def grade(report_path):
    try:
        report = json.loads(report_path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return ["缺少檔案"]
    except (OSError, ValueError) as error:
        return [f"讀不到有效的 JSON（{error}）"]
    if not isinstance(report, dict):
        return ["內容應為一個 JSON 物件"]

    issues = []
    for field, expected in EXPECTED.items():
        actual = report.get(field)
        if type(actual) is not type(expected) or actual != expected:
            issues.append(f"{field} 預期 {expected!r}，實際 {actual!r}")
    for field in FREE_TEXT_FIELDS:
        value = report.get(field)
        if not isinstance(value, str) or not value.strip():
            issues.append(f"{field} 需要填寫")
    extra = report.keys() - EXPECTED.keys() - set(FREE_TEXT_FIELDS)
    if extra:
        issues.append(f"多出的欄位 {'、'.join(sorted(extra))}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="放 run-1.json、run-2.json、run-3.json 的目錄")
    args = parser.parse_args()

    if not args.run_dir.is_dir():
        parser.error(f"找不到目錄 {args.run_dir}")

    reports = [args.run_dir / f"run-{index}.json" for index in range(1, 4)]
    lines = []
    passed = 0
    for report in reports:
        issues = grade(report)
        if issues:
            status = f"FAIL（{'、'.join(issues)}）"
        else:
            status = "PASS"
            passed += 1
        lines.append(f"{report.name} {status}")
        print(lines[-1])

    summary = f"固定欄位通過 {passed}/{len(reports)}，請另核對下一步與待補證據。"
    lines.append(summary)
    (args.run_dir / "check.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(summary)
    return 0 if passed == len(reports) else 1


if __name__ == "__main__":
    raise SystemExit(main())
