# ai-manhua-book-distill

> **版本**：`1.3.9`（2027-01-02，本地新增无限画布 DAG 生产思路，尚未推送远端）

`ai-manhua-book-distill` 是一个面向 **AI 漫剧 / AIGC 动画创作知识库与短剧生产工作流** 的 Agent Skill，按四大模块运行：**每日巡检、书目蒸馏、短剧生产、Skill 进化**。它用于把合法公开的图书元数据/目录/试读、平台合规规则、司法案例、第三方视频账号/营销材料以及工具实测记录整理为可审计的 Markdown 知识库，并提供基于 Python 标准库的索引生成、结构校验和敏感信息扫描脚本。

---

## 目录结构

```text
.
├── README.md
├── LICENSE                                  # CC BY-NC-SA 4.0（原创）+ 上游 MIT 声明对齐
├── .gitignore
└── skills/
    └── ai-manhua-book-distill/
        ├── SKILL.md                         # Skill 主入口说明与红线/工作流定义
        ├── CHANGELOG.md                     # 版本变更记录（1.0.0 – 1.3.9）
        ├── references/
        │   ├── 01-legal-boundaries.md       # [重建待Fan核] 版权与访问边界
        │   ├── 02-source-evaluation.md      # [重建待Fan核] 来源分级与引用格式
        │   ├── 03-distillation-schema.md    # [重建待Fan核] 逐本/工具蒸馏结构
        │   ├── 04-obsidian-conventions.md   # [重建待Fan核] Obsidian 约定与双链
        │   ├── 05-platform-compliance.md    # [重建待Fan核] 平台合规与视频账号分层
        │   ├── 06-recovery-and-audit.md     # [重建待Fan核] 恢复、去重与多 Agent 合并
        │   ├── 07-historical-numbering.md   # [重建待Fan核] 历史编号与进度口径
        │   ├── 08-daily-self-growth.md      # [重建待Fan核] 每日巡检与 Skill 自生长
        │   ├── 09-training-marketing-verification.md # [重建待Fan核] 培训/招商海报核验
        │   ├── 10-four-modules.md           # [重建待Fan核] 四大模块总控与确认门
        │   ├── 11-jimeng-local-agent-jianying.md     # [重建待Fan核] 即梦本地 Agent 操作剪映
        │   ├── 12-muse-network-multi-account-canvas.md # [重建待Fan核] Muse 多账号协作
        │   ├── 13-github-muse-video-skills.md        # GitHub Muse 视频/角色 Skill 核验（含 MIT 声明）
        │   └── 14-infinite-canvas-dag-production.md    # 无限画布 DAG 生产思路（整剧摊图/单镜重跑/BYOK 官方 API）
        ├── templates/
        │   └── book-entry.md                # [重建待Fan核] 书目蒸馏 Markdown 模板
        └── scripts/
            ├── build_index.py               # [重建待Fan核] 生成总索引与来源总表
            ├── validate_vault.py            # [重建待Fan核] Vault 结构/双链/引用校验
            └── secret_scan.py               # [重建待Fan核] 敏感信息与内部域名扫描
```

> 说明：标注 **`[重建待Fan核]`** 的文件，是在本机未找到原始文件后依据 `SKILL.md`、`CHANGELOG.md` 与 `references/13` 上下文重建的骨架与可运行实现，文件头均已明示「重建待Fan核，非原文」。

---

## 怎么安装

将 `skills/ai-manhua-book-distill/` 目录复制到你所用 Agent 的 Skill 目录（或通过你的 Vault 的 `skills/ai-manhua-book-distill/` 直接引用）：

```bash
# 示例：复制到本地 Skill 目录（按你的客户端实际路径调整）
cp -r skills/ai-manhua-book-distill <YOUR_SKILLS_DIR>/ai-manhua-book-distill
```

在 Obsidian 中使用时，将你的 **Vault 根目录**（`<VAULT_ROOT>`，需单独存放）作为库打开，以 `00_索引/总索引.md` 为首页。

---

## 依赖

- **Python 3.9+**（纯标准库，**无任何第三方 pip 依赖**）。
- 可选：`git`（仅用于本地版本控制）。
- 如需手动调用外部工具/API（如即梦、剪映、useapi 等），需对应环境与用户当次明确授权；本仓库**不自动安装第三方仓库、不存储也不索取明文凭证**。

---

## 快速校验命令

在仓库根目录或指定 `<VAULT_ROOT>` 上运行：

```bash
# 1. 语法检查
python -m py_compile skills/ai-manhua-book-distill/scripts/*.py

# 2. 生成/预览索引（默认 dry-run，加 --write 写入 00_索引/总索引.md 与 04_来源清单/来源总表.md）
python skills/ai-manhua-book-distill/scripts/build_index.py <VAULT_ROOT>

# 3. 校验 Vault 与 Skill 引用完整性
python skills/ai-manhua-book-distill/scripts/validate_vault.py <VAULT_ROOT> --skill-dir skills/ai-manhua-book-distill

# 4. 敏感信息扫描
python skills/ai-manhua-book-distill/scripts/secret_scan.py <VAULT_ROOT>
```

---

## 安全、授权与合规边界

1. **版权优先**：只收集合法公开内容（官方简介、目录、样章、官方规则、公开仓库等）；严禁盗版、付费墙/登录墙绕过、DRM 破解与编造元数据/案号/价格。
2. **当次授权原则**：新建公开仓库、推送远端、付费生成、账号绑定、发布、删除、覆盖、外发消息等外部写操作，**每次执行都必须取得用户当次明确授权，历史对话或过往任务中的授权不延续、不构成永久授权**。
3. **脱敏红线**：手机号、邮箱、身份证、银行卡、账号 ID、API Key、Token、私人合同与未公开剧本不得进入公开仓库。
4. **价格不固化**：涉及 Meta Muse / useapi.net 等易变价格与具体额度字段数字已按要求移除，正式使用前一律以官方后台、订阅合同与实时文档为准。
5. **非法律意见**：合规、著作权、AI 标识与备案内容仅为资料整理，重大决策须咨询专业律师与平台官方。

---

## Vault 数据层单独存放说明

本仓库仅存放 **Skill 方法论、模板与通用校验脚本**。以下内容属于个人/项目 **Vault 数据层**，应单独存放在私有 Vault 中，**不包含在本公开仓库内**：

- `00_索引/`、`01_书籍蒸馏/`、`02_平台规则与合规/`（含 `09_培训招商海报_入驻发行与IP授权核验.md` 等具体核验档案）
- `03_已恢复本地材料/`、`04_来源清单/`
- `05_抓取状态与缺口/`（含 `skill-tests/skill-smoke-test-2027-01-01.md` 及同名 JSON）
- `07_漫剧制作包_YYYY-MM-DD/`（具体项目 SOP、CSV/JSON 表、提示词库、验收清单）
- `research-staging/`、`private/`（子任务原始抓取稿与未脱敏材料）

---

## 许可证说明

- 本仓库原创方法、模板与脚本采用 **CC BY-NC-SA 4.0**（仅限原创部分）。
- `skills/ai-manhua-book-distill/references/13-github-muse-video-skills.md` 中引用的 `useapi/muse-api` 与 `sherazkhanbaloch/muse-ai-animation-skills` 照录/翻译段落遵循各自的 **MIT License**，完整版权与许可声明见 [LICENSE](LICENSE) 与 `references/13-github-muse-video-skills.md` 第 6 节。
- 被引用的第三方图书、网页、规则与案例版权归原权利人所有。
