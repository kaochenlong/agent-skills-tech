"""課堂用的 MCP STDIO server，只提供一個虛構工單計數工具。"""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys


PROTOCOLS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
PRIORITIES = ("P1", "P2", "P3")
TOOL_NAME = "count_open_tickets"


def init_data(path):
    if path.exists():
        raise SystemExit(f"資料庫已存在，請沿用或改用新的路徑。{path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE tickets (id TEXT PRIMARY KEY, priority TEXT, status TEXT)")
        db.executemany("INSERT INTO tickets VALUES (?, ?, ?)", [
            ("T-101", "P1", "open"), ("T-102", "P1", "open"),
            ("T-103", "P1", "closed"), ("T-104", "P2", "open"),
        ])


def count_open(path, priority):
    with closing(sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)) as db:
        return db.execute(
            "SELECT COUNT(*) FROM tickets WHERE status = 'open' AND priority = ?",
            (priority,),
        ).fetchone()[0]


def tool_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def dispatch(method, params, path):
    if method == "initialize":
        requested = params.get("protocolVersion")
        version = requested if requested in PROTOCOLS else PROTOCOLS[0]
        return {"result": {"protocolVersion": version, "capabilities": {"tools": {}},
                           "serverInfo": {"name": "course-tickets", "version": "1.0.0"}}}
    if method == "ping":
        return {"result": {}}
    if method == "tools/list":
        return {"result": {"tools": [{
            "name": TOOL_NAME,
            "description": "回傳指定優先等級的未結案虛構工單數量。",
            "inputSchema": {
                "type": "object", "properties": {"priority": {"type": "string", "enum": PRIORITIES}},
                "required": ["priority"], "additionalProperties": False,
            },
            "annotations": {"readOnlyHint": True},
        }]}}
    if method == "tools/call":
        if params.get("name") != TOOL_NAME:
            print("[audit] rejected unsupported tool", file=sys.stderr, flush=True)
            return {"error": {"code": -32602, "message": "Unknown tool"}}
        arguments = params.get("arguments", {})
        if (
            not isinstance(arguments, dict)
            or arguments.keys() != {"priority"}
            or arguments["priority"] not in PRIORITIES
        ):
            return {"result": tool_result("priority 必須是 P1、P2 或 P3", is_error=True)}
        priority = arguments["priority"]
        try:
            count = count_open(path, priority)
        except sqlite3.Error:
            print("[audit] read failed", file=sys.stderr, flush=True)
            return {"result": tool_result("工單資料庫讀取失敗", is_error=True)}
        print(f"[audit] {TOOL_NAME} priority={priority} count={count}", file=sys.stderr, flush=True)
        return {"result": tool_result(json.dumps({"priority": priority, "open_count": count}))}
    return {"error": {"code": -32601, "message": "Method not found"}}


def serve(path):
    for line in sys.stdin:
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            response = {"id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
                response = {"id": None, "error": {"code": -32600, "message": "Invalid request"}}
            elif "id" not in request:
                continue  # MCP notifications have no response.
            else:
                params = request.get("params", {})
                if isinstance(params, dict):
                    result = dispatch(request.get("method"), params, path)
                else:
                    result = {"error": {"code": -32602, "message": "Invalid params"}}
                response = {"id": request["id"], **result}
        print(json.dumps({"jsonrpc": "2.0", **response}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--init", action="store_true", help="建立練習資料庫後結束")
    args = parser.parse_args()
    database = args.database.resolve()
    if args.init:
        init_data(database)
    elif not database.is_file():
        parser.error("找不到課堂資料庫，請先執行 --init")
    else:
        serve(database)
