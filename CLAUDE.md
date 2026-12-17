# apex-code

zoosewu 的專案介紹站（GitHub Pages：`https://zoosewu.github.io/apex-code/`）與專案資料 API。
純靜態、不需建置：`index.html` + `assets/`，資料在 `api/v1/projects.json`。

## 規則

- **API 相容性**：遵守 [docs/API.md](docs/API.md) 的版本規則。v1 內只能新增欄位或選項值；
  刪除、改名、改型別、改意義一律開 `api/v2/`。每次改 `projects.json` 都要更新 `apiVersion`（修訂號或次版號）和 `updatedAt`，
  改格式時同步更新 `api/v1/schema.json`、`docs/API.md`、`api/index.json`。
- **網址**：API 內一律寫正式站的絕對網址（`https://zoosewu.github.io/apex-code/...`）。
- **語言**：多語欄位必須同時有 `zh-TW` 和 `en`。
- **名稱**：`name` 是一般英文（首字大寫、空格分隔，例如 `Zoo Downloader`），不用 camelCase、kebab-case 或中文；`id` 才用 repo 名稱。
- **順序**：`projects` 陣列順序就是顯示順序，由使用者指定，不要自行重排。
- **fork**：`upstream` 填 GitHub 上的 fork 來源；waypoint 由使用者認定為原創，`upstream` 保持 `null`。
- **連結**：一律指向 `zoosewu` 的 repo（包含 waypoint）。

## 接入指引的維護（docs/START.md、docs/INTEGRATION.md、docs/SCREENSHOTS.md）

- **docs/START.md 是新專案的唯一入口**：串起 zoo-release 的 ADOPTION.md（發布、更新、UI、授權）、README 規則與本 repo 的 INTEGRATION.md。兩邊的指引新增或改名文件時，同步更新 START.md 的步驟表。START.md 本身不帶版本，各專案的版本仍看兩段標記。

各專案依這兩份指引接入。使用者的要求：**指引盡量相容、避免更新；各專案只做必要的調整，其他都由 apex-code 負責。**

- **能在 apex-code 做的就不要推給專案**：縮放、裁切、轉檔、檔名正規化、介紹文字、相容舊格式，一律在同步時處理。
- **改指引前先判斷專案需不需要做事**：
  - 不需要（文字修正、補充說明、放寬規格、apex-code 能處理的變更）→ 直接改，不升版，不通知。
  - 需要 → 先問自己能不能改成 apex-code 處理；真的不行才升版：
    1. `tools/sources.json` 的 `integrationVersion` 加一，INTEGRATION.md 的「目前的指引版本」、段落範本的標記同步改。
    2. 在 INTEGRATION.md「變更紀錄」寫新版本與「專案要做的事」（只列必要動作）。
    3. 舊格式在 apex-code 這邊繼續相容，不要求專案重做已完成的部分。
- **升版後一定要提醒使用者**：列出需要更新的專案（`py tools/audit.py` 中版本落後的），並給可以直接貼到各專案的一句話：
  「更新 apex-code 指引（https://github.com/zoosewu/apex-code/blob/main/docs/INTEGRATION.md）」。
  提醒前確認指引已 push，否則各專案讀不到新版。
- **使用者說各專案改完後一定要檢查**：執行 `py tools/audit.py`（已 push 的話加 `--remote`），逐一回報通過與未通過的專案及原因。
- 舊版段落 `## 作品集（apex-code）`（沒有版本標記）視為 v1，`tools/audit.py` 已相容。

## 同步流程（使用者說「更新 <id>」或「全部更新」）

1. 從 `tools/sources.json` 找到來源。有本機路徑就讀本機，沒有就讀 GitHub（`https://api.github.com/repos/zoosewu/<id>`、README、Releases）。
2. 讀 README（含英文版）、版本設定檔（`Cargo.toml` / `package.json`）、`git log -1`、最新 Release。
3. 更新 `tagline`、`description`（中英）、`platforms`、`stack`、`version`（最新 Release tag，沒有就 `null`）、
   `license`、`install`、`updatedAt`（最後一次 commit 日期）。
4. 截圖：`py tools/sync_screenshots.py <id>`（指定分支用 `<id>@<branch>`）。腳本只同步通過 audit 的專案，
   複製到 `screenshots/<id>/` 並改寫 `projects.json` 的 `screenshots`。
   不是 16:10 或寬度超過 1280 的圖，要先縮放／裁切（腳本目前不處理，遇到時再補）。
   未 commit 的截圖不要同步，先提醒使用者到該專案 commit。
   **發布前逐張檢查截圖**沒有個人資料（帳號、Token、真實路徑、Email）。
5. 用 `py tools/check.py` 驗證格式，再本機預覽（`py -m http.server`）確認卡片顯示正常。
6. 回報變更內容；commit / push 依使用者指示。

## 專案來源

`tools/sources.json`：每個專案的本機路徑（`null` = 只在 GitHub）、預設分支、備註。新增專案時同時加進這裡和 `api/v1/projects.json`。
