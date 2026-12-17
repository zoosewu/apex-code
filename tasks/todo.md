# apex-code 專案介紹站

## 決策
- 部署：`zoosewu/apex-code` 的 GitHub Pages → `https://zoosewu.github.io/apex-code/`
- 資料：由 Claude 依指示讀取各專案後寫入 JSON（流程見 CLAUDE.md），不做自動爬取
- API：靜態 JSON；semver，路徑依主版號 `api/v1/`；v1 內只新增；破壞性變更開 v2，舊版同步更新 6 個月後凍結
- 語言：中英雙語
- fork：只標記（`upstream`）；waypoint 視為原創，連結指向 zoosewu
- 排序：陣列順序，使用者指定：zing、downloader、waypoint、type、overlay、karaver、kara-creator、ani
- 頁面：只做卡片列表
- 截圖：方案 B，各專案存 `docs/screenshots/`，同步時複製（docs/SCREENSHOTS.md）
- 渲染方式：各專案自行實作，apex-code 只提供指引

## 待辦
- [x] api/v1/projects.json、schema.json、api/index.json
- [x] 介紹頁 index.html（卡片、中英切換、深淺色）
- [x] docs/API.md（含版本規則）、docs/SCREENSHOTS.md
- [x] CLAUDE.md：同步流程 + 專案來源
- [x] tools/check.py 驗證（含反向測試）
- [x] 本機預覽驗證（桌面、英文、360px 無溢出）
- [x] git init + commit
- [x] 建立 GitHub repo `zoosewu/apex-code`、push（使用者）
- [x] docs/INTEGRATION.md：給各專案的單一入口（截圖 + CLAUDE.md 段落 + 回報）
- [x] 指引版本化（apex-code-integration 標記、變更紀錄）、相容舊段落、放寬截圖規格
- [x] tools/audit.py + tools/sources.json：檢查各專案接入狀態（含反向測試）
- [x] CLAUDE.md：指引維護規則（升版 → 提醒；改完 → audit）
- [x] vscode-project-manager 移出範圍（API 1.0.1）
- [x] 同步 7 個專案截圖（tools/sync_screenshots.py），逐張檢查無個人資料
- [x] waypoint 接入（2026-12-09 同步截圖、v0.4.0）
- [x] ani-gamer-history 的 chore/apex-code 已合併到 master，sources 用預設分支
- [x] 使用者指定正式排序（API 1.0.2）
- [x] 渲染方式：各專案自行實作，apex-code 只提供指引（docs/API.md「顯示清單」）
- [x] 第一版發布（2026-11-28）：從 GitHub 同步 7 個專案截圖、更新版本／授權（AGPL-3.0-only）／日期（API 1.0.3）
- [x] 全部更新（2026-12-09，API 1.0.6）：版本、日期、截圖，依 README 補 Zing 資料夾大小、Ani 資料夾／筆記／搜尋、Kara Creator 加 Svelte

## Review
- 9 個專案資料完成，驗證通過；只有 zoo-downloader 有截圖（取自 store/screenshots，中英各 3 張）。
- waypoint：zoosewu 上沒有 Release，`version` 為 null、`install` 為空；GitHub 最後 push 是 2026-06-03，本機有之後的 commit 尚未推上去。
- 授權未標示：zoo-downloader（README 徽章寫 MIT 但沒有 LICENSE 檔）、waypoint、zkaraver、ani-gamer-history。
- Chrome 擴充未連線，改用 headless Edge 截圖驗證。

## 待做（等使用者說「繼續」）
- [ ] 2026-12-09 的「全部更新」（API 1.0.6）還沒 commit / push（等使用者指示）
- [x] 單一入口（docs/START.md，放 apex-code、不升版）：讓新接入的專案一次拿到所有指引（zoo-release 的發布、自動更新、UI、授權，apex-code 的 INTEGRATION、SCREENSHOTS、API、README 名稱規則）。
