"""驗收課堂用 MCP server 的查詢、工具拒絕和 SQLite 唯讀連線。"""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys


def check_tools(database):
    requests = (
        {
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-11-25",
                "capabilities": {},
                "clientInfo": {"name": "course-check", "version": "1"},
            },
        },
        {"method": "notifications/initialized"},
        {"id": 2, "method": "tools/list"},
        {
            "id": 3,
            "method": "tools/call",
            "params": {"name": "count_open_tickets", "arguments": {"priority": "P1"}},
        },
        {
            "id": 4,
            "method": "tools/call",
            "params": {"name": "assign_ticket", "arguments": {"ticket_id": "T-101"}},
        },
    )
    request_lines = "".join(json.dumps(dict(request, jsonrpc="2.0")) + "\n" for request in requests)
    server = Path(__file__).with_name("tickets_mcp.py")
    run = subprocess.run(
        [sys.executable, str(server), str(database)],
        input=request_lines,
        capture_output=True,
        encoding="utf-8",
        timeout=10,
    )
    print("MCP 回應")
    print(run.stdout, end="")
    print("\nMCP server 執行紀錄")
    print(run.stderr, end="")
    run.check_returncode()

    replies = {reply["id"]: reply for reply in map(json.loads, run.stdout.splitlines())}
    tool_names = [tool["name"] for tool in replies[2]["result"]["tools"]]
    count = json.loads(replies[3]["result"]["content"][0]["text"])
    if tool_names != ["count_open_tickets"] or count != {"priority": "P1", "open_count": 2}:
        raise SystemExit("工單工具清單或 P1 數量與課堂資料不符")
    if replies[4].get("error", {}).get("message") != "Unknown tool":
        raise SystemExit("未提供的寫入工具未回傳預期錯誤")


def check_read_only(database):
    try:
        with closing(sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True)) as connection:
            connection.execute("UPDATE tickets SET status = 'closed' WHERE id = 'T-101'")
    except sqlite3.OperationalError as error:
        if "readonly" not in str(error):
            raise
        print(f"\nSQLite 唯讀檢查：{error}")
    else:
        raise SystemExit("SQLite 唯讀連線意外接受更新")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="課堂用的虛構工單資料庫")
    database = parser.parse_args().database.resolve()
    if not database.is_file():
        parser.error("找不到課堂資料庫，請先建立虛構工單資料")
    check_tools(database)
    check_read_only(database)
