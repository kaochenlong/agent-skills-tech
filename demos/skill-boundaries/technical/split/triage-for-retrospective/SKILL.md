---
name: triage-for-retrospective
description: 從一份具體的課堂 log 產生可交給事故檢討的排查 JSON。要做初步排查或確認交接欄位時使用。只要依現成排查結果寫檢討時跳過。
---

# 產出 log 排查交接檔

1. 從 `codex-lab` 專案根目錄，用課堂已驗證的 Python 3 指令執行 `.agents/skills/triage-app-log/scripts/summarize_log.py`，傳入指定的 log 路徑。輸入或腳本執行失敗時先回報原因。
2. 保留腳本給的計數、第一筆 ERROR 的行號、時間和原始訊息。讀 `.agents/skills/triage-app-log/references/patterns.md`，依證據填 `category`、`next_check` 和 `missing_data`。證據不足時用 `unknown`。
3. 依 `demos/skill-boundaries/technical/handoff-example.json` 的欄位整理實際結果，存成 `artifacts/skill-boundaries/triage.json`，供下一段撰寫事故檢討。
