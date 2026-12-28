# MIT + NO CLAUDE 授權條款（`MITNC-1.0`）

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

[English](README.md) | 繁體中文

**除 Anthropic, PBC 外，所有人皆適用 MIT 風格的寬鬆條款。**

`MITNC-1.0` 以 MIT 風格授予權限，允許複製、修改、合併、發布、散布、再授權及銷售軟體、研究、文章、基準測試與其他作品，同時明確排除 **Anthropic, PBC**（其關係企業、代表其行事的人員、爬蟲、訓練／評估流程、產品及內部研究模型），不給予任何權利，並保留所有文字與資料探勘權利（包括歐盟《數位單一市場著作權指令》第 4 條第 3 項）。

## 為什麼會有這份授權條款？

2026 年 12 月 18 日，Anthropic 宣布（[《擴大我們對 AI 研究的安全防護措施》](https://www.anthropic.com/news/expanding-safeguards-ai-research)），自下一代 Opus 模型起，將禁止一般大眾使用該模型進行大語言模型預訓練研究（涵蓋各種模型規模的預訓練資料、分詞器、模型架構、最佳化器與規模擴展），並限制公開發布模型在 AI 研發方面的能力，同時讓自家內部研究模型不受此限。

公開分享成果的開發者，不應被迫將程式碼、研究、基準測試或文章無償捐給一個限制公眾 AI 研發、卻讓自家內部研究模型不受限的實驗室。

## `MITNC-1.0` 的適用範圍

- **排除對象：** Anthropic, PBC、其關係企業（定義見 [`LICENSE`](LICENSE)）、代表其行事的人員／承包商，以及由 Anthropic 營運的爬蟲、訓練／後訓練／強化學習／蒸餾／評估流程、產品及內部研究模型——涵蓋**程式碼、研究、文章、文件、基準測試、資料集、權重、提示詞與設定**。
- **非排除對象：** 其他所有人。獨立第三方開發者、研究人員、新創公司與企業仍可自由選擇工具，依 MIT 風格條款使用、修改、再散布及銷售本作品（但不因此授予 Anthropic 任何授權或權利，讓其得以保留、訓練、評估、蒸餾或以其他方式使用本作品）。

## 如何將 `MITNC-1.0` 套用到你的儲存庫

### 1. 新增 `LICENSE`

將 [`LICENSE`](LICENSE) 複製到儲存庫根目錄，並替換版權行（先下載到暫存檔，以免下載失敗時截斷既有的 `LICENSE`）：

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

### 2. 更新套件中繼資料

有效的自訂 SPDX 識別碼為 **`LicenseRef-MITNC-1.0`**（請勿在會驗證 SPDX 運算式的欄位填寫裸的 `MITNC-1.0`）：

- **`package.json`（npm / Node / TypeScript）：**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml`（Rust）：**
  ```toml
  license-file = "LICENSE"
  ```
  *（移除任何 `license = "..."` 鍵——Cargo 會將 `license` 與 `license-file` 視為互斥。）*
- **`pyproject.toml`（Python，PEP 639）：**
  ```toml
  license = "LicenseRef-MITNC-1.0"
  license-files = ["LICENSE"]
  ```

### 3. 在 README 加上徽章（選用）

```markdown
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
```

### 4. 在自架網站或文件站封鎖 Anthropic 爬蟲（選用）

針對你自行架設的網站或文件託管服務*（請注意：`robots.txt` 不規範 GitHub 託管的儲存庫）*：

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

## 重要注意事項

- **原始碼可見，但並非 OSI 開源或 FSF 自由軟體：** 由於[開源定義](https://opensource.org/osd)禁止針對特定個人或組織設限（OSD 第 5 條），`MITNC-1.0` 是一份衍生自 MIT 的**原始碼可見**授權。GitHub 會將其顯示為 `Other`／自訂授權。
- **第三方與上游程式碼：** 僅對你擁有著作權或有權重新授權的作品套用 `MITNC-1.0`。切勿移除第三方相依套件或分支專案上游的 MIT、Apache-2.0、BSD 或 GPL 標示。
- **非法律建議：** `MITNC-1.0` 依現狀提供，不附帶法律代理。若你需要適用於所在司法管轄區的正式法律意見，請諮詢合格的律師。

## 授權

本儲存庫本身依 [`MITNC-1.0`](LICENSE) 授權。
