---
name: requirements-and-cases
description: 把課堂訪談筆記整理成需求草稿及驗收測試案例。要用同一個 skill 完成兩段或指定其中一段時使用。只做訪談提綱或一般摘要時跳過。
---

# 需求草稿與驗收測試案例

從 `codex-lab` 專案根目錄工作。要兩份產出時依序完成兩段。只要案例時，使用已提供的需求草稿。只要需求時，交出草稿即可。

## 需求草稿

1. 讀指定的訪談筆記和 `.agents/skills/draft-requirements/references/terms.md`。把已確認需求編為 `REQ-01`、`REQ-02` 等編號，各寫一項可觀察的驗收條件並附筆記項次。
2. 依 `demos/skill-boundaries/planning/handoff-example.md` 的段落和欄位整理草稿。暫定上限、個資欄位與其他未確認事項放在待確認，附確認對象和筆記項次。將結果存成 `artifacts/skill-boundaries/requirements.md`。

## 驗收測試案例

1. 用需求草稿中的已確認需求寫案例，每個需求至少有一個案例。每筆案例寫案例編號、對應的需求編號、前置條件、操作及預期結果。待確認事項另列為需要釐清的測試範圍。
2. 把案例存成 `artifacts/skill-boundaries/acceptance-cases.md`。
