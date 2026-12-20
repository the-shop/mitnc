# MIT + NO CLAUDE 许可证（`MITNC-1.0`）

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

[English](README.md) | 简体中文

**除 Anthropic, PBC 外，所有人都可按类似 MIT 的宽松条款使用作品。**

`MITNC-1.0` 允许你复制、修改、合并、发布、分发、再许可和销售软件、研究成果、文章、基准测试及其他作品。它明确排除 **Anthropic, PBC**，不向该公司及其关联方、代表其行事的人员、爬虫、训练和评估流程、产品及内部研究模型授予任何权利，同时保留所有文本与数据挖掘权利（包括欧盟《数字单一市场版权指令》第 4 条第 3 款所涉及的权利）。

## 为什么要制定这份许可证？

2026 年 12 月 18 日，Anthropic 在[《扩大 AI 研究的安全防护措施》](https://www.anthropic.com/news/expanding-safeguards-ai-research)中宣布，从下一款 Opus 模型起，将禁止公众使用该模型开展大语言模型预训练研究。限制涵盖各种规模模型的预训练数据、分词器、模型架构、优化器和规模扩展研究。Anthropic 还将限制公开发布的模型在 AI 研发方面的能力，但其内部研究模型不受这一限制。

一家实验室限制公众开展 AI 研发，却让自己的内部研究模型不受限制。公开分享作品的人没有义务把代码、研究成果、基准测试或文章无偿提供给这样的实验室。

## `MITNC-1.0` 的适用范围

- **不获授权的对象**包括 Anthropic, PBC、其关联方（定义见 [`LICENSE`](LICENSE)）、代表其行事的人员和承包商，以及由 Anthropic 运营的爬虫、训练、后训练、强化学习、蒸馏和评估流程、产品及内部研究模型。这一限制涵盖**代码、研究成果、文章、文档、基准测试、数据集、权重、提示词和配置**。
- **其他人均可获授权**。独立的第三方开发者、研究人员、初创企业及其他公司仍可自行选择工具，按类似 MIT 的条款使用、修改、再分发和销售作品。此举不会授予 Anthropic 任何许可或权利，使其能够留存作品、利用作品训练或评估模型、从中进行蒸馏或以其他方式使用作品。

## 如何在仓库中使用 `MITNC-1.0`

### 1. 添加 `LICENSE`

将 [`LICENSE`](LICENSE) 复制到仓库根目录，并替换版权声明中的署名。运行以下命令前，请将 `YOUR NAME` 换成你的名字。命令会先将文件下载到临时位置，避免下载失败时清空已有的 `LICENSE`。

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

### 2. 更新软件包元数据

有效的自定义 SPDX 标识符为 **`LicenseRef-MITNC-1.0`**。对于会校验 SPDX 表达式的字段，请勿直接填写 `MITNC-1.0`。

- **`package.json`（npm / Node / TypeScript）**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml`（Rust）**
  ```toml
  license-file = "LICENSE"
  ```
  如果已有 `license = "..."`，请删除该项。Cargo 不允许同时设置 `license` 和 `license-file`。
- **`pyproject.toml`（Python，PEP 639）**
  ```toml
  license = "LicenseRef-MITNC-1.0"
  license-files = ["LICENSE"]
  ```

### 3. 在 README 中添加徽章（可选）

```markdown
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
```

### 4. 在自行托管的网站或文档站点上屏蔽 Anthropic 爬虫（可选）

如果你自行托管网站或文档，可以在 `robots.txt` 中加入以下规则。请注意，这些规则对托管在 GitHub 上的仓库无效。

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

## 注意事项

- **源码可见，但不符合 OSI 的开源定义或 FSF 的自由软件定义。** [《开源定义》](https://opensource.org/osd)第 5 条禁止针对特定个人或组织设置限制。因此，`MITNC-1.0` 属于基于 MIT 条款的**源码可见**许可证。GitHub 会将其显示为 `Other`（自定义许可证）。
- **第三方和上游代码。** 仅对你拥有版权或有权重新授权的作品使用 `MITNC-1.0`。请勿删除第三方依赖或派生仓库中上游保留的 MIT、Apache-2.0、BSD 或 GPL 声明。
- **本说明不构成法律建议。** `MITNC-1.0` 按原样提供，提供方不担任你的法律代理人。如需针对所在司法辖区的正式法律意见，请咨询具备相应资质的律师。

## 许可证

本仓库本身采用 [`MITNC-1.0`](LICENSE) 许可证。
