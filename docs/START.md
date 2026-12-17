# 新專案接入（給各專案）

zoosewu 的專案都依照同一組指引：發布、自動更新、UI、授權、README 與作品集。這份文件是**唯一入口**，照順序做完即可。
寫給**要接入的專案**（以及在那個專案工作的 AI 助手）。**不要修改 zoo-release 或 apex-code repo**；指引有問題時在回報中提出。

使用者只要對新專案說：

> 依 https://github.com/zoosewu/apex-code/blob/main/docs/START.md 接入

## 步驟

| | 做什麼 | 照哪份文件 |
|---|---|---|
| 1 | 發布流程：慣例式提交、`release.yml@v1`、推 tag 發布 | zoo-release [ADOPTION.md](https://github.com/zoosewu/zoo-release/blob/main/docs/ADOPTION.md) 的 A |
| 2 | 自動更新、新版本橫幅、「關於」頁（含「作者的其他專案」） | 同上的 B |
| 3 | 授權：AGPL-3.0-only＋商業授權、貢獻授權、PR 勾選 | 同上的 C |
| 4 | README | 下面的「README」 |
| 5 | 作品集截圖 | apex-code [INTEGRATION.md](INTEGRATION.md) 的步驟 1 |
| 6 | 在本專案的 CLAUDE.md（或 AGENTS.md）貼上兩段標記 | ADOPTION.md 的 D、INTEGRATION.md 的步驟 2，**兩段都原文照貼** |
| 7 | 回報 | 下面的「回報」 |

各步驟可以分開 commit；push 依使用者指示。

## README

apex-code 從 README 整理作品集的介紹文字，所以 README 要有：

- **主標題**：App 名稱，一般英文、每個字首字大寫、空格分隔（例如 `# Zoo Downloader`），與作品集的名稱一致（zoo-release UI.md 第 2 節）。
- **一句話介紹**：緊接在標題下，說明這是什麼、給誰用。
- **平台**：可以在哪些平台執行（Windows、macOS、Linux、瀏覽器、Docker…）。
- **安裝**：從 Releases 下載哪個檔案，或 Docker 的部署方式。
- **授權**：照 LICENSING.md 的「README 的授權段落」。
- 中英文 README：主要語言寫 `README.md`，另一種語言寫 `README.en.md`（或 `README.zh-TW.md`），開頭互相連結。只有一種語言時在回報中說明。

## 需要使用者處理的（在回報中列出）

- 簽章用的 secrets `ZOO_SIGNING_KEY`、`ZOO_SIGNING_PASSWORD`（由使用者統一設定，專案不用處理；金鑰的產生、保存與輪替見 zoo-release [SIGNING.md](https://github.com/zoosewu/zoo-release/blob/main/docs/SIGNING.md)）。
- ruleset：把 `agreement / agreement` 設為必要檢查（LICENSING.md 5.4）。
- GitHub repo 的描述（About）：用 README 的一句話介紹。
- 把本專案加進作品集：使用者轉告 apex-code 後，由 apex-code 同步。

## 回報

一次回報以下內容：

- 完成的步驟（1–6），沒做到的原因
- 測試 Release 的結果
- 截圖清單（檔名、尺寸、中英說明）
- 上面「需要使用者處理的」項目
- 指引不適用或需要使用者決定的部分

## 已接入的專案

不用重做。之後各自的指引更新時，使用者會說「更新 zoo-release 規範」或「更新 apex-code 指引」，照 CLAUDE.md 裡那兩段標記的說明做。
