# 10 · 四大模块总控、确认门、状态机与 Skill 进化

> [!WARNING]
> **重建待Fan核，非原文**
> 本文件未在本地 Obsidian Vault（`D:\LLMWiki知识库`）或豆包工作数据目录找到原稿，当前内容依据 `SKILL.md` 与 `CHANGELOG.md`（1.3.0–1.3.6）的引用上下文重建骨架。原稿详表与测试集细目待 Fan 核对补齐。

## 1. 四大模块总览与交接

| 模块 | 目标 | 主要输入 | 主要输出 | 禁止事项 |
|---|---|---|---|---|
| **1. 每日巡检** | 24h 公开增量 + 历史缺口补抓 | 索引/来源/缺口/CHANGELOG | 巡检报告、更新台账、待核候选 | 用旧资料凑数、自动外发或推公开仓 |
| **2. 书目蒸馏** | 合法检索、逐本蒸馏、去重审计 | 书目线索、公开来源、历史编号 | 书目 MD、来源总表、缺口报告 | 编造元数据/目录、并发覆盖总表 |
| **3. 短剧生产** | 从合规核验到制作包/审片交付 | 蒸馏资料、剧本、资产、用户 brief | SOP、CSV/JSON 制作包、台账、任务证据 | 未当次确认付费生成、重复扣费、虚报已验证 |
| **4. Skill 进化** | 沉淀稳定规则、测试盲评、版本回滚 | 巡检/生产失败模式、真实证据 | Skill 补丁、测试结果、CHANGELOG | 无实跑证据声称已验证 |

## 2. 短剧生产阶段与确认门

标准流程：

1. **IP 与合规核验**
2. **选题改编与剧本台词**
3. **角色 / 场景 / 道具资产**
4. **分镜节拍与提示词批次**
5. **多账号 / 多 Agent 协作与 GitHub Skill / 第三方 API 核验**（如涉及，见 `references/12`、`references/13`）
6. **付费确认门**：付费生成前必须出具批次预览、参数指纹与**确认码**；**提示词、参考图、台词、参数或输出路径任一变化后，原确认码立即失效**，须重新预览并取得用户当次明确确认。
7. **执行与异步任务回收**：先保存供应商任务 ID，状态不明先查询/轮询，严禁盲目重发导致重复扣费。
8. **回收、审片与剪辑**（即梦本地 Agent 操作剪映时遵循 `references/11`）
9. **发布与结算**（必须人工当次确认）

### 批次台账建议字段

`task_id`、`episode`、`shot_id`、`account_alias`、`repo_version`、`provider_service`、`auth_method`、`credential_location`（仅描述路径/环境变量名，严禁明文）、`input_hash`、`output_dir`、`confirmation_code`、`provider_task_id`、`quota_status`、`error_code`、`retry_count`、`cost_limit`、`claimed_at`、`submitted_at`、`returned_evidence`、`commercial_rights_status`、`data_upload_scope`、`conflict_flag`、`status`。

## 3. 任务状态机与断点续跑

```text
pending -> claimed -> running -> review -> done
                       |
                       +-> blocked / failed
```

- 超时或网络中断先按 `provider_task_id` 查询原任务状态。
- `blocked`（额度耗尽、需人工安全验证、缺授权等）停止并上报，不得自动购买或绕过。

## 4. Skill 进化分级（E0—E3）与盲评/回滚

| 等级 | 含义 | 自动化/人工属性 |
|---|---|---|
| **E0** | 脚本体检（语法、引用完整性、结构校验、脱敏） | 可自动化 |
| **E1** | 独立读评（规则冲突、边界漏洞、许可一致性） | 审阅检查 |
| **E2** | 独立实跑与盲评（开发集与留出集对照） | 可控样例实跑 |
| **E3** | 真实环境验证（真实账号、付费、发布、外发、远端推送） | 人工当次授权项；未授权时单列 `manual_pending`，不混入自动化分母 |

修改顺序：**先删、再改、再移动、最后新增**。无实跑证据时只能标「未验证」；保留旧版本以便回滚。

## 5. 方法论借鉴记录（仅限机制，未复制第三方代码/文本）

- `alchaincyf/darwin-skill`（MIT — Copyright (c) 2026 alchaincyf (花叔)）：评估、实跑、盲评、保留/回滚、人类确认。
- `eternityspring/shuohao-skills`（Apache-2.0）：剧本/分镜/提示词拆分、节拍对账、生成批次。
- `zenstory-ai/drama-skills`（MIT — Copyright (c) 2026 drama-skills contributors）：确认码、参数指纹、任务 ID、断点续跑、审核处理。
- `UnderleveledBuilder/awesome-short-drama-skills`（CC0-1.0）：分类索引、许可证标注、人工核对与未实测区分。

> 注：上述仅为流程与字段设计借鉴，**不构成**对外部写操作、账号授权、代码复制或仓库推送的永久授权。

## 6. Muse 生视频 GitHub Skill 与第三方 API 对标索引

详见 `references/13-github-muse-video-skills.md`（其中 `useapi/muse-api` 与 `sherazkhanbaloch/muse-ai-animation-skills` 含 MIT 许可的照录/翻译摘要及完整版权声明）。
