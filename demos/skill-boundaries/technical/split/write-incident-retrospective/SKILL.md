---
name: write-incident-retrospective
description: 根據已核對的課堂排查 JSON 與事件時間線撰寫事故檢討草稿。已有排查交接檔時使用。只有原始 log 或單問錯誤名詞時跳過。
---

# 撰寫事故檢討草稿

1. 讀 `artifacts/skill-boundaries/triage.json` 和指定的事件時間線。對照 `demos/skill-boundaries/technical/handoff-example.json` 確認交接欄位齊備。缺文件或必要欄位時先回報缺項。
2. 依序寫事件摘要、已知影響、時間線、後續與待確認。引用第一筆 ERROR 的行號、時間和證據。時間線保留 UTC+8。依交接檔與時間線整理已知現象、處置和恢復時間，未確認的影響筆數與根因留在待確認。
3. 把草稿存成 `artifacts/skill-boundaries/retrospective.md`。
