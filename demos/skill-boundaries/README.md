# 講師示範合併與拆分 skill

同一份練習資料先用一個 skill 做完兩段，再拆成兩個 skill 各做一段。兩版用同一個模型和相同的練習資料，最後核對交付物。比較時記下在哪裡交接，以及改了一個欄位之後要重測哪一段。

## 事前準備

1. 在其他 Git 專案以外，從原版 `codex-lab` 複製兩份練習資料夾，例如 `lab-combined` 和 `lab-split`，保留隱藏的 `.agents/`。
2. 技術軌選 `demos/skill-boundaries/technical/`，規劃軌選 `demos/skill-boundaries/planning/`。把 `combined/` 底下的 skill 資料夾複製到第一份副本的 `.agents/skills/`。把 `split/` 底下的兩個 skill 資料夾複製到第二份副本的 `.agents/skills/`。每個 skill 保有自己的資料夾和 `SKILL.md`。
3. 在桌面 App 的 Codex 把兩個副本各加成一個本機專案，分別設為各自的主要資料夾。用 `$` 選取下方提示裡的 skill。保留原版的 log 計數腳本與用語對照，讓兩種設計使用相同資源。

## 技術軌的 log 排查與事故檢討

兩版都用 [結帳 log](../../data/checkout.log) 和 [事件時間線](technical/incident-timeline.md)。排查 JSON 的樣子見 [交接範例](technical/handoff-example.json)。

**合併版**在一個新對話執行。

> 用 $triage-and-retrospective 排查 data/checkout.log，再根據 demos/skill-boundaries/technical/incident-timeline.md 寫事故檢討草稿。把兩份產出存到 artifacts/skill-boundaries/。

**拆分版**先在新對話產出排查 JSON。

> 用 $triage-for-retrospective 排查 data/checkout.log，把交接 JSON 存成 artifacts/skill-boundaries/triage.json。

先核對交接檔，再開第二個新對話。

> 用 $write-incident-retrospective 讀 artifacts/skill-boundaries/triage.json 和 demos/skill-boundaries/technical/incident-timeline.md，把事故檢討草稿存成 artifacts/skill-boundaries/retrospective.md。

兩版的 `triage.json` 都應有 1 則 WARN、2 則 ERROR。第一筆錯誤在第 3 行，時間為 `2026-11-30T09:05:03+08:00`，類型為 `connection_timeout`。`retrospective.md` 應寫到部分結帳請求需要重試、09:12 恢復，以及受影響筆數和根因待確認。

比較改版時，試著在交接 JSON 增加 `log_path`，讓檢討報告也寫出證據來自哪個檔案。先改交接範例。合併版修改同一份 `SKILL.md` 的排查輸出和報告步驟。拆分版各改一份，先核對排查是否交出路徑，再用新交接檔重跑檢討報告。

## 規劃軌的需求文件與驗收測試案例

兩版都用 [分行預約訪談筆記](../../data/interview.md)。確認的需求、編號和待確認事項見 [交接範例](planning/handoff-example.md)。

**合併版**在一個新對話執行。

> 用 $requirements-and-cases 整理 data/interview.md 的需求草稿與驗收測試案例，把兩份產出存到 artifacts/skill-boundaries/。

**拆分版**先在新對話產出需求草稿。

> 用 $requirements-for-acceptance 整理 data/interview.md，把交接草稿存成 artifacts/skill-boundaries/requirements.md。

先對照訪談筆記核對需求與待確認事項，再開第二個新對話。

> 用 $write-acceptance-cases 讀 artifacts/skill-boundaries/requirements.md，把驗收測試案例存成 artifacts/skill-boundaries/acceptance-cases.md。

兩版的 `requirements.md` 都應能回查訪談第 2、3、4 點，並保留第 5、6 點在待確認。`acceptance-cases.md` 要能用需求編號回查這三項需求，分別驗證選時段、預約確認簡訊和當日預約名單。

比較改版時，試著在已確認需求新增「適用對象」欄，讓案例的前置條件能寫出由客戶或分行人員操作。先改交接範例。合併版修改同一份 `SKILL.md` 的需求欄位和案例步驟。拆分版各改一份，先核對需求稿有沒有交出對象，再用新草稿重跑案例。
