# 04 · Obsidian 约定与索引规范

> [!WARNING]
> **重建待Fan核，非原文**
> 本文件未在本地 Obsidian Vault（`D:\LLMWiki知识库`）或豆包工作数据目录找到原稿，当前内容依据 `SKILL.md` 的目录约定与阶段 D 要求重建骨架。原稿细则待 Fan 核对补齐。

## 1. Vault 目录结构

```text
<VAULT_ROOT>/
├── README.md
├── 00_索引/总索引.md
├── 01_书籍蒸馏/
│   ├── 漫剧创作/
│   └── AIGC动画与角色/
├── 02_平台规则与合规/
├── 03_已恢复本地材料/
├── 04_来源清单/来源总表.md
├── 05_抓取状态与缺口/
├── research-staging/
└── skills/ai-manhua-book-distill/
```

## 2. Frontmatter 规范

- 使用 UTF-8 编码、标准 YAML Frontmatter（首行 `---`，闭合 `---`）。
- 书目条目至少包含：`title`、`author`、`publisher`、`isbn`、`category`、`status`、`source_level`、`accessed_at`、`tags`。
- 未查到的字符串字段填 `""` 或 `"未检索到"`，数组字段填 `[]`。

## 3. 双链（Wikilinks）规范

- 优先使用 `[[文件名]]` 或 `[[相对路径/文件名|显示名]]` 关联书目、来源与合规规则。
- 代码块（```` ``` ````）、行内代码（`` `...` ``）、`<script>` 标签与 JSON 片段中的 `[[...]]` 不应被视为双链（校验脚本需剥离上述片段后再检查断链）。

## 4. 标签与命名

- 标签统一使用小写英文或简短中文，如 `book-distillation`、`ai-manhua`、`compliance`。
- 文件名避免操作系统非法字符（`\ / : * ? " < > |`），跨平台优先使用 `-` 或 `_` 分隔。
- 索引首页固定为 `00_索引/总索引.md`，来源汇总固定为 `04_来源清单/来源总表.md`，由 `scripts/build_index.py --write` 生成。
