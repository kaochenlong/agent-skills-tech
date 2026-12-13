---
name: triage-app-log
description: 從應用程式 log 找出第一筆錯誤、告警次數與後續排查方向。使用者要排查一份具體的 log 檔時使用。只問錯誤名詞、一般 SQL 調校或事故檢討時跳過。
---

# 應用程式 log 排查

1. 取得使用者指定的課堂 log 檔路徑。缺路徑就請對方補上。若使用者指定講師提供的同一份 log 的計數結果，讀取該結果。其餘情況在 Codex 本機專案內用可用的 Python 3 執行本 skill 的 `scripts/summarize_log.py`，把指定的 log 路徑作為參數。執行失敗時回報錯誤與缺少的前置條件。
2. 有 ERROR 時讀 [錯誤類型對照](references/patterns.md)，依計數結果的第一筆 ERROR 和 log 裡的相關 WARN 判斷現象。證據不足時把 `category` 寫成 `unknown`。
3. 回覆一個 JSON 物件，填入計數結果提供的 `warning_count`、`error_count`、`first_error_line`、`first_error_at` 和 `evidence`，再補 `category`、`next_check`、`missing_data`。`evidence` 保留錯誤訊息原文。若計數結果沒有 ERROR，保留 `null` 值並把 `category` 寫成 `unknown`。
4. 交出前核對次數、行號及時間。`next_check` 寫一個值班人員能採取的下一步，`missing_data` 寫還缺的證據。這個流程只做本機 log 判讀。
