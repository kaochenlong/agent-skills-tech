---
name: triage-and-retrospective
description: 在課堂專案從 log 排查事件，再根據值班紀錄撰寫事故檢討草稿。要用同一個 skill 完成兩段或指定其中一段時使用。單問錯誤名詞時跳過。
---

# Log 排查與事故檢討

從 `codex-lab` 專案根目錄工作。要兩份產出時依序完成兩段。只要事故檢討時，使用已提供的排查 JSON。只要排查時，交出 JSON 即可。

## 排查

1. 用課堂已驗證的 Python 3 指令執行 `.agents/skills/triage-app-log/scripts/summarize_log.py`，傳入指定的 log 路徑。輸入或腳本執行失敗時先回報原因。
2. 保留腳本給的計數、第一筆 ERROR 的行號、時間和原始訊息。讀 `.agents/skills/triage-app-log/references/patterns.md`，依證據填 `category`、`next_check` 和 `missing_data`。證據不足時用 `unknown`。
3. 依 `demos/skill-boundaries/technical/handoff-example.json` 的欄位整理實際結果，存成 `artifacts/skill-boundaries/triage.json`。

## 事故檢討

1. 讀排查 JSON 和指定的事件時間線。缺任一份先請對方補齊。
2. 依序寫事件摘要、已知影響、時間線、後續與待確認。引用第一筆 ERROR 的行號、時間和證據。時間線保留 UTC+8。把證據支持的現象、處置和恢復時間寫清楚，未確認的影響筆數與根因留在待確認。
3. 把草稿存成 `artifacts/skill-boundaries/retrospective.md`。
