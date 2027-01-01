# 13 · GitHub 上的 Muse 生视频与短剧生产 Skill 核验

- 版本：v1.1（2027-01-01，随 1.3.8 完成 MIT 许可全文对齐、当次授权口径修订与周期表述清理）
- 主题：核验 GitHub 公开仓库中与 Muse 生视频、Muse 短剧/动画生产、Muse 账号任务协作相关的 Skill。
- 证据等级：A 为 Meta 官方文档/新闻稿/条款；B 为 GitHub 仓库 LICENSE、README、SKILL.md、脚本源码等可直接读取的一手材料；C 为第三方文章、教程、应用商店或媒体转述；X 为未取得。
- 价格口径：按既有脱敏要求，本文件不固化 Meta 官方模型 API 按秒计费、第三方接口固定订阅费及相关套餐金额、单价或额度消耗比例；正式使用前以官方后台、订阅合同和实时文档为准。
- 许可边界：本文件第 1.1、1.2 节包含照录或翻译自 `useapi/muse-api`（MIT）与 `sherazkhanbaloch/muse-ai-animation-skills`（MIT）的内容，相关段落不适用本仓库原创部分的 CC BY-NC-SA 4.0，而保留其原始 **MIT License**；完整版权与许可声明见文末第 6 节及根目录 `LICENSE`。
- 重要边界：本轮核验的是“GitHub 仓库中的 Skill/脚本/工作流”，不是 Meta 官方 API 或官方 Muse Agent 能力。第三方网关、Cookie、API Token、订阅账号、额度、商用授权、地区可用性和风控均需以对应服务实时文档、合同、后台和本机实测为准。

## 0. 本轮核验结论

1. **存在可直接用于“提示词/资产/质检/生产分工”的 Muse 短剧 Skill，但没有发现一个已证明可由 Meta 官方 API 一键完成整集的 Skill。**
2. `useapi/muse-api` 是本轮最接近“命令行提交 Muse 视频任务”的公开实现：它通过第三方 useapi.net REST API 调用用户已绑定的 Muse 订阅，支持图片、视频、上传、下载、轮询、`assetId` 链式输入、账号额度读取和错误码提示；但它不是 Meta 官方 API，也不提供多账号无限画布、自动分账、版权共享或整集编排。
3. `sherazkhanbaloch/muse-ai-animation-skills` 提供导演、编剧、视觉开发、分镜、动画、声音、剪辑等角色 Skill。其文档明确把 Muse 视为“用户自己的生产 Agent”，不假设存在专有 API；适合借鉴角色契约、稳定 ID、`production.json`、帧级时间轴、版本影响记录和交接字段，不能把它当作自动生成器。
4. 本轮新读取的 `muse-screenwriter`、`muse-storyboard-artist`、`muse-sound-director`、`muse-visual-development` 均已取得完整 `SKILL.md` 正文；仓库 `LICENSE` 已取得，为 MIT。
5. 此前已核验但本轮未重新读取源码的仓库仍按历史记录保留；若要引用其代码、价格、接口或许可证，应在实际使用前重新抓取最新文件。
6. 所有第三方 Skill 均未在当前环境完成真实生成、付费、账号绑定、Cookie 登录、共享空间写入、多账号并发或剪映导出验证。

## 1. 已完整读取的仓库与 Skill

### 1.1 `useapi/muse-api`

- 仓库：<https://github.com/useapi/muse-api>
- 本轮读取文件：
  - `skills/muse-video/SKILL.md`，SHA-256 前缀 `3457b4c19ad0d02a02c9c7158c0a3299429c957b`；
  - `LICENSE`，SHA-256 前缀 `afc6314de6a45bb846f0ab434e91c4f7ff76f37e`；
  - `skills/muse-video/scripts/_common.sh`，SHA-256 前缀 `ba1ba0d6fbafdb70c170be877b6cdc9ca61b9f31`。
- 许可证：MIT。版权声明：`Copyright (c) 2026 useapi.net`。
- 访问日期：2027-01-01。
- 证据等级：B（仓库文件和脚本源码）；其中额度状态、Muse 行为描述来自仓库 README/SKILL 文档，属于第三方服务方口径，不是 Meta 官方条款。价格与计费数字已按用户要求删除。

#### 1.1.1 仓库自述能力

`skills/muse-video/SKILL.md` 的 frontmatter 原文要点：

```yaml
name: muse-video
description: Make AI images and videos of up to 30 seconds with sound using Meta's Muse agent (muse.ai) through the useapi.net Muse API, on the user's Muse subscription (the free plan works). Text to image, combining up to 9 photos into one picture, editing an image, restoring and colorizing an old photo, image to video with spoken dialogue (make a photo talk), and video to video such as replacing a person in a clip. Files chain by assetId with no re-upload. Downloads the .webp or .mp4. Use when the user asks for a Muse or Meta Muse image or video, a talking photo, an old photo restored or animated, a face or person swapped in a video, or a short AI video with dialogue from the command line. Needs curl, jq and a USEAPI_TOKEN environment variable.
license: MIT
compatibility: Needs bash, curl, jq and network access to api.useapi.net. Requires a useapi.net API token (USEAPI_TOKEN) and a Muse account (muse.ai, free or paid) added to useapi.net with the Muse setup.
metadata:
  author: useapi.net
  homepage: https://github.com/useapi/muse-api
```

文档说明：

- 脚本调用 <https://useapi.net/docs/api-muse-v1>，这是第三方 REST API，运行在用户自己的 Muse 订阅上；`useapi.net is not affiliated with Meta`。
- 每个任务消耗账号当前周期的 Muse 额度；具体周期和消耗以后台及实时文档为准。
- 运行前需要：
  - `USEAPI_TOKEN`；缺失时应向用户索取 useapi.net API token；
  - 已把 Muse 账号添加到 useapi.net；
  - `curl`、`jq`。
- `USEAPI_EMAIL` 可选，用于指定已添加的 Muse 账号；未设置时 API 会选择一个有额度的健康账号。
- 同一任务的所有输入必须位于同一 Muse 账号；如果用户有多个账号并上传文件，应设置 `USEAPI_EMAIL`。
- 不要打印、回显或写入文件保存 token。

#### 1.1.2 最快命令路径

原文：

```bash
scripts/image.sh "<prompt>" [image_1=<assetId> ...]
scripts/video.sh "<prompt>" [image_1=<assetId> video_1=<assetId> ...]
```

- 每个脚本把进度输出到 stderr，把保存文件路径输出到 stdout；图片为 `.webp`，视频为 `.mp4`。
- 任务记录保存在产物旁边的 `.json` 文件中。
- 新文件的 `assetId` 记录在 `.result.assets[0].assetId`，可传给下一个任务。
- `OUT_DIR` 设置输出目录，默认为当前目录。
- 文档给出的耗时估计：图片 20–60 秒；10 秒视频 60–140 秒；30 秒视频约 4 分钟。
- 视频建议后台运行或设置至少 10 分钟超时；一个任务运行时不要启动第二个副本。

文生图示例：

```bash
scripts/image.sh "In exactly 16:9 aspect ratio (landscape), a cinematic photo of a vintage motorcycle on wet cobblestones at night, fog, 35mm film."
```

照片说话示例：

```bash
IMG=$(scripts/upload.sh grandma.jpg)
scripts/video.sh "Animate image_1 with the same portrait frame: she looks up at the camera, smiles and says softly: \"You came back.\" Keep her face exactly as in image_1." image_1="$IMG"
```

#### 1.1.3 `assetId` 链式输入

文档明确：

- Muse 生成的每个文件保留在该账号的 Muse workspace 中，其 `assetId` 可直接作为下一个任务的 `image_N` 或 `video_N`，无需重复上传。
- 上传只应使用用户自己的文件；`upload.sh` 免费、不消耗额度，同一文件总是得到同一 ID。

多图合成、图生视频、视频换人示例：

```bash
BIKE=$(scripts/upload.sh bike.jpg); RIDER=$(scripts/upload.sh rider.jpg); BEACH=$(scripts/upload.sh beach.jpg)
PIC=$(scripts/image.sh "In exactly 16:9 aspect ratio (landscape), the woman from image_2 riding the motorcycle from image_1 through the surf of the beach in image_3. Use the beach from image_3 exactly as photographed. Keep her face and the motorcycle exactly as in the images." \
  image_1="$BIKE" image_2="$RIDER" image_3="$BEACH")
PIC_ID=$(jq -r '.result.assets[0].assetId' "${PIC%.*}.json")
CLIP=$(scripts/video.sh "Animate image_1 in exactly 16:9 aspect ratio: she rides through the waves and shouts: \"Nothing beats this view!\" Keep her face and the motorcycle exactly as in image_1." image_1="$PIC_ID")
CLIP_ID=$(jq -r '.result.assets[0].assetId' "${CLIP%.*}.json")
NEW=$(scripts/upload.sh other-woman.jpg)
scripts/video.sh "Edit video_1: replace the rider with the woman from image_1, keep everything else the same. Instead of the original line she shouts: \"Catch me if you can!\" Keep the 16:9 frame." video_1="$CLIP_ID" image_1="$NEW"
```

#### 1.1.4 额度与价格口径

用户要求删除 Meta 官方模型 API 按秒计费、useapi.net 固定订阅费、Muse 付费套餐价格及具体消耗比例等价格口径；本 Skill 不再记录或引用这些数字。

仓库文档称，Muse 按账号周期计量；`scripts/account.sh` 可实时读取套餐层级、已用比例和重置时间等字段。具体字段名称、周期、套餐价格、每条视频消耗、免费视频秒数、重置时间、额度耗尽后的处理和第三方服务收费，均不在本文件中固化；正式使用前必须重新读取 useapi.net 文档、Muse 后台和订阅合同。

#### 1.1.5 提示词写法

仓库给出的规则：

- **没有模型、画幅、分辨率、时长等参数**：必须写在提示词中。
- **画幅**：写 `in exactly 16:9 aspect ratio`，也支持 `9:16`、`1:1`、`4:5`、`3:4`、`21:9` 等。
- 文档举例：`Cinematic 16:9 landscape photo` 曾返回 3:2；图生视频默认保持起始图比例，除非提示词要求其他比例。
- **时长与分辨率**：在提示词开头写时长，最长 30 秒，例如 `Make one 30-second video`；不写时长时 Muse 自行选择。视频约为 720p 且带声音；要求 1080p 或 4K 不会增加细节。
- **图片尺寸**：WebP，约 250 万像素；更大尺寸需明确写出，例如 `Make this image exactly 2560x1792 pixels`，最高约 460 万像素。
- **对白**：台词放在引号中，例如 `she says softly: "..."`；建议一到两句短句。
- **输入命名**：在提示词中使用 `the woman from image_2 riding the motorcycle from image_1` 等名称；如果提示词引用了未传入的输入，API 返回 `400`。
- **保持项**：明确写 `keep her face exactly as in image_1`、`use the beach from image_3 exactly as photographed: same position, not mirrored or redrawn`。
- **动画与编辑**：
  - `Animate image_1 ...` 从该图片开始生成片段；
  - `Edit video_1: replace the rider with the woman from image_1, keep everything else the same` 用于编辑视频。
- **老照片修复**：列出划痕、褪色、颗粒、上色等修复项，并强调 `the same framing, crop and aspect ratio as image_1`。
- `result.text` 是 Muse 自己的最后一条消息，例如 `Done. 30 seconds, 16:9 landscape`，可转给用户。

#### 1.1.6 分步控制命令

```bash
JOB=$(scripts/generate.sh video "Animate image_1: ..." image_1="$IMG")   # 只发送一次并打印 job id
scripts/wait-job.sh "$JOB" > job.json                                     # 每 10 秒轮询，打印最终记录
scripts/download.sh job.json ./out                                        # 保存 .mp4 并打印路径
jq -r '.result.assets[0].assetId' job.json                                # 取得片段 assetId，供下一任务使用
```

脚本表：

| 脚本 | 接口 |
|---|---|
| `image.sh "<prompt>" [image_1..9=<assetId>]` | 生成、等待、下载图片，打印 `.webp` 路径 |
| `video.sh "<prompt>" [image_1..9= video_1..3= audio_1..3=]` | 生成、等待、下载视频，打印 `.mp4` 路径 |
| `upload.sh <file>` | 上传 jpeg/png/webp/mp4/mov/webm/mp3/wav/m4a/ogg，最大 50 MB，打印 `assetId` |
| `generate.sh image\|video "<prompt>" [key=value ...]` | 也支持 `replyUrl`、`replyRef`；打印任务 ID |
| `wait-job.sh <jobid>` | 轮询直到完成，打印任务记录；失败时退出码 1 并给提示 |
| `download.sh <job.json\|-\|assetId> [OUT_DIR] [NAME]` | 保存 `muse_<type>_<time>.<webp\|mp4>`，打印路径 |
| `account.sh [email]` | 读取账号当前周期额度状态（具体周期与口径以后台及实时文档为准）；不传 email 时读取最近使用账号 |

完整选项：<https://useapi.net/docs/api-muse-v1>。

文件不会被 API 删除，仍保留在账号 Muse workspace，可通过 `assetId` 再次下载；任务记录保留 7 天，之后返回 `410`。

#### 1.1.7 超时、断点与重复扣费防护

文档明确：

- `generate.sh`、`image.sh`、`video.sh` 对每个任务只发送一次，绝不自动重试；失败后重发可能重复消耗额度。
- 如果运行中断且已经记录 `job j...-bot:muse`，不要重新运行生成命令；应使用任务 ID 恢复：

```bash
scripts/wait-job.sh "<jobid>" > job.json && scripts/download.sh job.json
```

- 读取任务、读取账号、上传和下载不消耗额度；这些脚本可在网络错误和 `5xx` 时安全重试。

#### 1.1.8 错误码与处理

| 错误 | 文档解释 |
|---|---|
| `400` | 参数被拒绝；可能是输入类型错误、不同账号输入混用，或提示词引用了未传入的输入。未消耗额度。 |
| `401` | token 错误。 |
| `404` | Muse 账号未添加、任务不存在，或文件已不在 Muse workspace。 |
| `410` | 任务记录超过 7 天；若有 `assetId`，文件可能仍在 workspace。 |
| `403` | 任务级：Muse 因内容原因拒绝或要求确认；重复相同提示词无用，应改写提示词或更换输入。请求级：该 ID 属于另一个 API token。 |
| `412` | 额度耗尽；可换账号或等待后台显示的重置时间。 |
| `429` | 账号达到 `maxJobs`（默认 10）或 Muse 限流约一分钟；未生成内容，约一分钟后可发送一次，不要循环。 |
| `503` | 未生成内容；可能是 Muse 不可达或 Muse 自身失败。相同请求重试通常安全。 |
| `502` | Muse 生成了文件但 API 无法读取；不要自动重提，应告知用户并把任务 ID 交给 useapi.net 支持。 |
| `504` | Muse 未及时完成，但可能已经生成文件；应先查 `GET /jobs/<jobid>?history=true`，并在再次运行前询问用户。 |
| `596` | Muse 账号需要处理：Meta 安全检查或密码变更；用户需登录 <https://muse.ai> 并重新添加账号。 |

`_common.sh` 还显示：

- API 基础地址可由 `USEAPI_API` 覆盖，默认 `https://api.useapi.net/v1/muse`；
- token 通过 `Authorization: Bearer $USEAPI_TOKEN` 发送，并用 stdin 传给 `curl -H @-`，避免出现在进程列表；
- 上传限制为 52,428,800 字节（50 MB）；
- `api()` 不重试生成请求；`api_poll()` 只对读取请求的网络错误、`429`、`5xx` 最多重试 3 次，间隔 10 秒，`596` 不重试；
- `start_job()` 以 `async=true` 提交并从响应中提取 `jobid`。

#### 1.1.9 与本 Skill 短剧流程的衔接

可借鉴的最小闭环：

1. 主控在任务台账中记录 `task_id`、`episode`、`shot_id`、`account_alias`、`prompt_version`、`reference_assets`、`provider_task_id`、`output_path`、`file_hash`、`cost`、`status`。
2. 执行账号先通过 `account.sh` 读取额度和重置时间；额度不足时标记 `blocked`，不自动购买。
3. 同一任务的图片、视频、音频和上传文件必须属于同一 Muse 账号；多账号并行时，每个账号使用独立 `USEAPI_EMAIL` 和独立结果目录。
4. 生成命令只提交一次；网络超时、`504`、状态不明时先轮询原任务，不盲目重发。
5. 产物下载后计算哈希、记录实际时长/分辨率/音频/费用和 `assetId`，再进入质检。
6. 若要把 `assetId` 传给下一镜，必须确认该资产仍在对应账号 workspace，且提示词中的 `image_N`、`video_N`、`audio_N` 与实际上传顺序一致。
7. 第三方 token、Muse 账号绑定、付费订阅、账号安全检查、内容审核和商用授权均需用户人工确认；不得自动注册、购买、付款、发布、删除或外发。

不能把该仓库写成：

- Meta 官方 API；
- 已验证可在所有地区、账号和网络环境使用；
- 支持多账号共享额度、素材、版权或无限画布；
- 能自动完成整集、自动分账或自动发布；
- 其免费额度、价格、分辨率、时长和错误码在未来仍不变。

### 1.2 `sherazkhanbaloch/muse-ai-animation-skills`

- 仓库：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills>
- 许可证：MIT。版权声明：`Copyright (c) 2026 sherazkhanbaloch and contributors`。
- 本轮新读取：
  - `skills/muse-screenwriter/SKILL.md`，SHA-256 前缀 `b64d03ef1997e4b64706d0c1823ca2433a3656f3`；
  - `skills/muse-storyboard-artist/SKILL.md`，SHA-256 前缀 `43dc6e9927501dc07cc2416214d107f46464c592`；
  - `skills/muse-sound-director/SKILL.md`，SHA-256 前缀 `40f24cc223092ce930ac6b4c445554109ecb2304`；
  - `skills/muse-visual-development/SKILL.md`，SHA-256 前缀 `1f6e4ee5a9e5ae193af105407c26799babc64bce`；
  - `LICENSE`，SHA-256 前缀 `8dd0469809d67d219ef6c1feb0707b9abf1d8f21`。
- 访问日期：2027-01-01。
- 证据等级：B（仓库文件）。
- 关键边界：这些 Skill 把 Muse 定义为“用户自己的生产 Agent”，明确不假设存在专有图片、视频、模型或渲染 API；它们是角色流程和文档规范，不是自动生成器。

#### 1.2.1 `muse-screenwriter`

frontmatter 原文：

```yaml
name: muse-screenwriter
description: Develop ideas into complete animation stories, treatments, beat sheets, timed screenplays, dialogue, and scene breakdowns for Muse AI, the user's own production agent. Use for animated shorts, full films, episodes, explainers, adverts, music videos, adaptations, screenplay revisions, or converting a story into production-ready animation writing.
```

核心要求：

1. 读取用户 brief、已有故事、剧本、风格圣经和生产状态；保留指定前提、受众、语言、语气、时长、画幅和结局；区分有意变更与意外漂移。
2. 若属于电影项目，读取 `production.json`；如可用，使用 Muse Animation Director 的生产契约。
3. 只在缺失选择会实质改变故事或使改编不可能时提问；小的创意细节记录为假设。
4. 直接交付写作结果，不用“可能的想法清单”替代剧本。
5. 项目文件保存在项目工作目录，不写入已安装 Skill；使用可移植的项目相对 POSIX 路径；凭据和过期签名 URL 不进入记录。

故事契约应记录：

- 一句话前提和受众预期情绪；
- 主角/焦点主体、可见目标、对抗、赌注和结果变化；
- 主题（以戏剧问题或对比表达）；
- 必需内容、排除项、素材来源和需核验的事实主张；
- 目标时长、语言、已知画幅、预期动画方式；
- 反复出现的角色、地点、道具及稳定 ID；
- 当前交付范围：概念、treatment、完整剧本、具体场景或修订。

故事脊柱要求：

- 先解决开端、转折点、高潮/核心回报和结尾，再扩展昂贵序列；
- 每个序列必须改变局势、观众理解或角色选择；
- 每场有即时目标、障碍、动作和后果；删除重复节拍，除非重复服务于升级或刻意笑点；
- 先建立铺垫再兑现；跟踪承诺、谜团、情绪转折和反复视觉母题；
- 规划可见的叙事手段：运动、构图机会、面部表演、实体物件、声音和对比；
- 为反应、理解、转场和情绪释放预留时间，不能只预算台词。

动画可执行场景字段：

- 场景 ID、地点 ID、室内/室外、时间、估计帧预算；
- 在场角色及入场连续性状态；
- 简短戏剧目的和结束时变化的状态；
- 现在时、可见动作、可表演节拍；
- 台词归属稳定角色 ID，仅在需要时给简短表演方向；
- 承载意义的声音、音乐或静默提示；
- 退出状态：角色位置、物品持有、情绪、未解决动作和已揭示信息。

对白要求：

- 每个说话者有不同意图和措辞，避免所有角色都解释主题；
- 朗读或使用可用的临时语音工具评估交付；没有录音测量时，时间标注为估计；
- 把停顿、打断、情绪变化、呼吸和视觉动作计入时间预算；
- 删除冗余说明和已经可见的重复描述；
- 维护人名、自造词、缩写和多语言台词的发音表；
- 保留请求语言；本地化时为意义和表演重写并重新计时，不能假设翻译句子占用相同帧数；
- 明确画外音、旁白、内心独白、歌唱和群戏对白。

帧预算：

- 使用项目有理帧率，例如 `{ "num": 24, "den": 1 }` 和整数帧；
- `frames = round(seconds × num / den)`；
- 保持场景时间预算总和与约定成片时长一致；
- 估计时间在动画或表演朗读确认前不得写成实测；
- 剧本预算与最终镜头时间线分开；剪辑阶段按有序镜头时长减进入重叠计算，不能重复扣同一转场。

连续性与修订：

- 维护 `story/story-state.json`，按稳定项目 ID 建立角色侧车；
- 跟踪角色欲望、知识、关系、情绪、弧光；物品持有、服装变化、受伤、损坏、天气、时间、地点；
- 跟踪待兑现铺垫、已兑现回报、观众与角色分别知道的事实、来源约束、决策、未解决问题和完成的场景版本；
- 剧集区分系列正典与单集状态；非线性故事同时记录故事时间线和呈现顺序；
- 并行编剧应分配不同场景或序列及其进入/退出契约，由主控集中裁决连续性和语气，不能覆盖同一剧本或共享 manifest。

影响记录：

- 识别最新权威草稿和精确修改要求；
- 保留未变场景 ID 和材料；变更场景及剧本版本号；
- 列出受影响场景 ID、事实、时间、对白、角色设计、道具或地点变化；
- 标记依赖的分镜、配音、口型、动画、字幕和剪辑需要复审；
- 不因剧本版本提高就丢弃已有生成媒体，只识别真正失效的输入；
- 保留旧版本可恢复；助手审查不等于用户批准。

交接字段：

```text
role
source_versions
affected_ids
artifacts
proposed_manifest_updates
checks
open_issues
next_actions
```

并应包含底层场景和剧本版本，供导演在合并前检测过期输入。时间必须标明是估计、表演实测还是动画预览验证；剧本状态应标明草稿、已审草稿或用户明确批准版本。

#### 1.2.2 `muse-storyboard-artist`

frontmatter 原文：

```yaml
name: muse-storyboard-artist
description: Create cinematic storyboards, shot lists, camera plans, continuity handoffs, and frame-timed animatics for Muse AI animated films, episodes, trailers, explainers, and short videos. Use when turning a screenplay into shots, planning visual storytelling, timing dialogue and action, reviewing coverage, or revising an animatic for production.
```

核心要求：

1. 读取用户 brief、当前剧本、视觉圣经、参考资产、交付格式和已有镜头计划。
2. 如可用，按 skill 名称解析 `Muse Animation Director`，读取 `references/production-contract.md`，保留权威 schema 和命名。
3. 读取 `production.json`，使用有理帧率、`target_frames`、画幅、稳定 ID、修订和已有决策。
4. 识别当前任务：新镜头计划、视觉板、定时动画预览、覆盖修复或有限修订；不扩大到未要求的工作。
5. 只在缺失信息会阻断有意义决策时提问；否则记录合理假设并继续。
6. 识别实际可用的图像、绘图、剪辑、播放和音频工具；没有媒体工具时交付分镜规范和镜头表，并明确只是生产文档。

项目规模：

| 项目 | 规划重点 |
|---|---|
| 短视频或广告 | 立即建立视觉前提，保护可读动作和字幕，为结尾或行动号召计时。 |
| 叙事短片 | 建立场景目标、揭示、反应和视觉回报结尾。 |
| 剧集或长片 | 先概述序列，按可管理批次完成完整场景，维护主时长台账。 |
| 解说或音乐片 | 把视觉变化绑定到意义、旁白、演示或音乐乐句，避免任意切镜。 |

视觉序列设计：

- 每个场景有视觉目标：观众到结尾必须理解、感受或期待什么；
- 识别动作轴、角色位置、入场、出场、视线和关键道具；先建立地理关系；
- 选择能传达每个节拍的镜头；信息、情绪、强调或空间清晰度变化时增加新镜头；
- 分别指定景别、机位高度、角度、镜头意图、构图、前景/背景关系、机位运动和主体运动；
- 跨切保持屏幕方向和视线；越轴时用建立镜头、中性角度或明确方向提示；
- 除非刻意揭示，否则先因后果；为物理动作预留预期和恢复；
- 反应镜头、插入镜头和切出镜头只有在改善意义或覆盖剪辑时使用；
- 选择经济的动画方案：把困难接触、人群、复杂运镜和长连续动作留给真正值得的节拍。

镜头台账字段：

- 稳定序列、场景、镜头 ID，如 `SQ001`、`SQ001_SC001`、`SQ001_SC001_SH001`；
- 重排后保持 ID 稳定；插入、替换、退役镜头使用显式关系；
- 故事目的和覆盖的精确剧本节拍；
- 角色、地点、道具、服装、灯光、参考资产 ID 及版本；
- 起始姿势、动作节拍、结束姿势、情绪变化、镜头进入/离开连续性；
- 机位、构图、前景遮挡或焦点转移；
- 对白和声音提示 ID 及时间依赖；
- `duration_frames`、`transition_in_frames` 和所需源素材余量；
- 所需面板、制作难度、未解决依赖；
- 修订、状态、实际产物路径。

帧计算规则：

- 帧率使用有理值，例如 `{ "num": 24, "den": 1 }`；
- 剪辑决策使用整数帧，秒数仅用于显示；
- `duration_frames = D` 的局部可见区间为 `[0, D)`，面板区间也使用半开区间；
- 第一个镜头 `start_frame = 0`、`transition_in_frames = 0`；
- 后续镜头开始帧 = 前一镜头结束帧减去进入重叠；
- 结束帧 = 开始帧 + `duration_frames`；
- 序列总帧数 = 镜头时长之和减去进入重叠之和；
- 每个重叠必须短于相邻两个镜头；中间镜头的进入与退出重叠之和不得超过其时长；
- 多层合成需单独表示；不能重复扣减同一转场；
- 源素材余量位于计划可见时长之外，不是额外时间线；每个镜头时长已包含其参与的重叠；
- 每个镜头用有序面板覆盖 `[0, duration_frames)`；不得留下意外空隙，也不能把排他结束帧当作额外显示帧；
- 镜头和序列总数必须与 `target_frames` 对账；片头、字幕、停留和转场都计入运行时长；
- 修订时应重新分配节拍，而不是全局加速。

对白与表演：

- 有录制或生成对白时保留精确措辞、语言、发音、交付和版本；
- 只有文本时，语音时长是临时估计并明确标注；不能声称字数必然保证自然表演；
- 为反应、呼吸、动作准备、停顿和笑点保留时间；
- 标记无法自然容纳的台词，并提出缩短台词、加长镜头、改变动作或其他有动机的剪辑修复；
- 可见口型动作应与目标对白版本对齐；后续变更需标记动画和声音修订；
- 声音引导和尾音要刻意使用；声音提示时间独立于画面是否切镜。

分镜面板与动画预览：

- 任务要求实际画板时，用可用视觉工具生成；通过工具支持的机制引用已批准角色和地点资产；
- 早期画板优先可读调度而非精细度；当文字渲染不可靠时，不要把标识符、镜头描述和时间放进生成图；标签和字幕用可靠排版工具组装；
- 一个面板不能证明复杂动作清晰，应提供足够面板解释重要姿势、机位变化和情绪节拍；
- 每个面板对照视觉圣经检查角色数量、相对比例、服装、道具手、灯光方向、轴线和视线；修正版保存为新版本并保留审查历史；
- 竖屏和横屏分别设计构图，检查面部、手势、道具、字幕和环境；不能假设中心裁切保留故事；
- 动画预览使用真实面板、帧台账和可用音频组装；保留项目帧率和预期转场重叠；占位符必须明确标注；
- 可加入临时声音、粗略对白或节拍轨帮助判断节奏，并标记临时资产和替换要求；
- 简单推拉只用于表达机位意图；结果是 animatic，不是完成的角色动画；
- 导出带镜头 ID 或时间显示的审查副本，同时保留干净版本；
- 检查导出文件时长并实际播放；记录按镜头 ID 和帧范围的发现；接受剪辑后更新时间台账和受影响声音偏移；
- 没有渲染器或剪辑器时，交付有序面板包、时间表和组装规范，并明确动画预览未渲染。

交接：

- 版本化镜头计划和面板索引；
- 实际分镜图或画板页（如已生成）；
- 渲染的动画预览及观察到的元数据（如已生成）；
- 时长对账和未解决制作依赖；
- 给动画师和声音导演的逐镜机位、动作、连续性、参考和音频交接；
- 给导演和剪辑师的有序修订清单；
- 标准字段 `role`、`source_versions`、`affected_ids`、`artifacts`、`proposed_manifest_updates`、`checks`、`open_issues`、`next_actions`；
- 真实路径或 `null` 加原因；
- `reviewed` 表示 Agent 已检查；用户批准只在用户实际给出时记录。

#### 1.2.3 `muse-sound-director`

frontmatter 原文：

```yaml
name: muse-sound-director
description: Direct dialogue, narration, character voices, lip-sync preparation, music, Foley, ambience, localization, and final audio mixes for Muse AI animated films and videos. Use for voice casting, timed speech, soundtrack creation, multilingual dubbing, pronunciation repair, sound continuity, audio stems, loudness measurement, or fixing speech and picture synchronization. Coordinate with the Muse animation production manifest and use only available, verified audio tools.
```

核心要求：

1. 读取 brief、剧本、角色圣经、当前剪辑和 `production.json`；如可用，解析 `muse-animation-director` 并读取生产契约。
2. 识别阶段：临时对白、最终配音、口型准备、声音设计、本地化或混音。
3. 保留已确立语言、角色身份、场景意图和授权创意决定。
4. 检查可用的语音、录制、对齐、音乐、剪辑和计量工具，记录版本与实际能力。
5. 普通生产工作使用已有授权；只有缺失信息会实质阻断结果时才提问。
6. 渲染器不可用时继续做提示表和时间工作，并报告缺失能力和待处理媒体。
7. 不假设连接的 TTS 支持声音克隆、音素时间、情绪或 SSML；提供供应商字段前必须读取当前文档。
8. 使用原创角色声音或授权录音；不得创建对真实人物的未授权模仿。

生产契约：

- 保留 `SQ001`、`SQ001_SC001`、`SQ001_SC001_SH001` 等序列/场景/镜头 ID；
- 角色用 `CHR001` 风格 ID，音频提示用 `AUD001` 风格 ID，其他资产用 `ASSET001` 风格 ID；
- 从项目读取有理 `fps`、整数 `target_frames`、`audio_sample_rate`，不得静默修改；
- 音频提示使用绝对项目帧位置 `start_frame` 和正整数 `duration_frames`；
- 每个音频条目至少为 `{id, kind, path, start_frame, duration_frames, status}`；
- 真实资产不存在时 `path` 为 `null`，缺失材料保持计划状态；
- 音频状态与导演契约一致；生成不等于审查，审查不等于用户批准；
- 按稳定 ID 写版本化侧车；导演顺序合并 `production.json`；
- 对白、声音设置、源录音、生成配音和剪辑决定分别可恢复；
- 路径为项目相对路径并在项目内解析；供应商标识和采样精确修剪保存在侧车；
- 原生生成声音处理记录为保留、替换、分离或静音。

配音与声音身份：

- 每个说话角色记录角色 ID、语言/地区、表演年龄、质感、音域、节奏和情绪克制；
- 记录实际工具、声音 ID、版本（如暴露）、授权参考录音；
- 记录人名、自造词、地名、缩写、数字和语码转换的发音注意；
- 提供中性句、情绪句和轻声句展示音域；
- 记录选定配音片段 ID 和审查来源：Agent 审查或用户明确批准；
- 用温暖、干声、轻气声、审慎等描述，不复制名人；
- 跨场景复用同一已批准声音设置；大批次前渲染代表句，检查身份漂移、语言处理和伪影；
- 同一已获用户当次确认的创意选择在本次任务内不重复请求批准；涉及新费用、外部写操作或跨任务复用须重新取得用户当次明确授权。

对白与旁白：

- 每个话语分配稳定台词 ID，并链接到场景、镜头和说话者；
- 分开保存剧本文本、口播文本、字幕文本、发音文本和表演方向；
- 表演方向不进入口播载荷，除非工具明确支持结构化方向字段；
- 指定戏剧意图、强调、停顿、呼吸、打断和画外状态；
- 保留有意义的犹豫和静默，不用语音填满每帧；
- 故事未定稿时可用临时语音控制节奏；每个临时文件和提示在侧车中标为 `temporary`，不得静默提升为最终音频；
- 字数估计只是规划估计，实际录音后才能固定时间；
- 若选定视频生成片段自带对白，应保留该原生音轨，避免意外叠加第二条相同人声。

对白超时修复顺序：

1. 调整交付或停顿，不扭曲角色；
2. 若编辑已取得用户当次明确授权，做忠实缩短台词；
3. 向导演请求镜头时长或剪辑改变，并给出精确帧差；
4. 重新录制或生成台词；避免仅为猜测时长而明显压缩语速；
5. 不得截断最后音节或删除故事节拍来隐藏时间问题。

口型与音画同步：

- 流水线允许时，先确定选定对白再做最终口型动画；
- 把精确选定音频资产、台词文本、语言、镜头相对起始时间和实测时长传给动画 Skill；
- 只有工具实测时才提供音素或词边界，估计边界必须明确标注；
- 原生音视频生成时，把选定音画对作为一个依赖一起审查；
- 检查语音起始、张嘴、双唇闭合、停顿和最终嘴部落位；
- 不仅读转写，还要听并核对名字和精确措辞；
- 无法检查时不得声称帧精确口型同步；
- 替换配音后，标记依赖的口型动画和字幕重新审查；
- 剪辑改变后，从新时间线重算绝对提示位置，而不是叠加旧偏移。

声音世界：

- 对照当前剪辑为场景定位，按叙事目的分配提示；
- 对白、旁白、Foley、点音效、环境声和音乐在提示表中分开；
- 记录来源、授权或生成证明、入出帧、透视和预期突出度；
- 动作声绑定接触帧：脚步、落地、抓取、开关、撞击和衣物运动；
- 匹配距离、房间声、材质和机位透视，避免远近物体响度相同；
- 同地点剪辑保持环境声连续，地点或时间转换时刻意改变；
- 用反应声和静默支持情绪转折，而不是装饰每个动作；
- 音乐按场景弧、动机、入口、出口和对白空间设计；请求足够尾音供剪辑淡入淡出；记录循环和接缝测试；
- 使用原创或授权音乐并保留署名要求；没有证据不得声称生成音乐已商业清理；
- 临时参考音乐与最终授权或生成音乐分开。

本地化：

- 为每种语言建立分支，链接源台词 ID 和源修订；
- 保留故事意图、可能的笑点、角色关系、名字和事实意义；
- 为目标语言改编习语和句长，而不是逐字硬译；
- 字幕保留原生剧本，发音指导单独提供；除非用户要求，不用罗马化替代；
- 批量前用实际语音引擎检查语码转换和专名；
- 测量译后语音并与每个镜头可用对白窗口比较；
- 用忠实台词改编、表演变化或记录在案的剪辑改变解决时间冲突；
- 音素或交付变化后重建或复查口型；
- 记录是否有熟练说话者审查语言，不得暗示未发生的审查。

混音与测量：

- 使用项目采样率、声道布局、剪辑修订和目标交付；
- 从对白表演开始，围绕可懂度和故事动态平衡环境声、音效和音乐；
- 只在改善结果时清理，检查金属降噪、泵感、刺耳齿音和截断呼吸；
- 保持场景转场平滑，不抹掉有用对比或刻意静默；
- 检查立体声定位、必要时单声道兼容和意外相位抵消；
- 交付配置包含数字响度、真峰值限制、容差、声道布局和测量方法；
- 限制来自目标平台规范或记录在案的创意交付决定，不把一个响度数字当成电影、广播、流媒体和社交视频的通用要求；
- 目标未知时，把审查配置标为临时并保留未母带混音；
- 测量完整节目和编码交付物，区分综合响度、样本峰值和真峰值；
- 保留测量报告；未测量字段写未知，不得编造响度读数；
- 导出完整混音及请求的对白、音乐、音效分轨，保持相同时间线起点和时长；
- 依赖多轨的处理要记录，避免后续求和不可预测；
- 不得分别归一化每个分轨后声称其和能重现母带。

实际听审：

- 完整听最终混音，或精确记录未审查段落；
- 检查每句对白是否遗漏、替换、说话人错误、重复词和误读；
- 检查入口、出口、转场和场景尾音是否与画面匹配；
- 检查是否有重复原生音频、意外静音、削波、暴露循环或未完成临时素材；
- 检查解码导出时长、采样率、声道、响度、真峰值和起始偏移；
- 必要时做低音量或小扬声器审查；无法听审时，把机器检查和听审分开，听审保持待办。

交接：

- 返回音频侧车，字段包括 `role`、`source_versions`、`affected_ids`、`artifacts`、`proposed_manifest_updates`、`checks`、`open_issues`、`next_actions`；
- 包含音频 ID、实际路径、提示帧、选定配音片段和依赖镜头 ID；
- 附对白表、声音提示表、发音词典、混音配置和测量证据；
- 只有文件实际存在时提供完整混音和分轨；
- 按台词或提示 ID 列出剩余修复及受影响画面/字幕依赖；
- 说明生成了什么、听了什么、测了什么、仍待处理什么；
- 可编辑时间和字幕文本发给 `muse-film-editor`；该 Skill 不负责发布影片。

#### 1.2.4 `muse-visual-development`

frontmatter 原文：

```yaml
name: muse-visual-development
description: Create animation style bibles, consistent character designs, expression and pose sheets, locations, props, color scripts, and reusable visual references for Muse AI, the user's own agent. Use for visual development of animated films or videos, 2D/3D character continuity, environment design, asset preparation, reference-image generation, or correcting visual drift between shots.
```

核心要求：

1. 读取创意 brief、当前剧本、提供的参考和已有视觉圣经；保留艺术方向、受众、角色身份、画幅和交付约束。
2. 有 `production.json` 时读取；通过 frontmatter 名称定位 `Muse Animation Director`，不依赖兄弟目录名。
3. 识别实际可用的图像、绘图、建模和渲染工具；生成或编辑资产前读取相关工具或 Skill 说明。
4. 选择实际视觉方法：手绘 2D、剪纸/绑定 2D、3D、定格感、生成视频或刻意混合。
5. 小的设计细节记录为假设；只有缺失资产或重大风格选择会阻断工作时才提问。
6. 项目资产和状态保存在项目目录，不写入已安装 Skill；使用项目相对 POSIX 路径；供应商 ID 单独保存；外部资产物化后再把本地路径写入 manifest；凭据和过期签名 URL 不进入项目记录。

视觉语言：

- 建立简短风格契约，覆盖：
  - 形状语言、比例、剪影和简化程度；
  - 线条处理、表面/材质行为、纹理和细节密度；
  - 调色板角色及必要的明确颜色参考；
  - 灯光逻辑、阴影处理、深度、大气和对比度；
  - 透视、构图、镜头/机位惯例和背景复杂度；
  - 影响设计的运动特征：挤压拉伸、关节范围、变形、步进时间或克制表演；
  - 影片或单集的情绪色彩推进；
  - 必须保持不变的元素和场景允许变化。
- 用可观察属性表达风格；用户提供参考作品或艺术家时，提取有用视觉特征，但不声称输出复制其资产或技法。
- 可在请求或具体未决决策需要比较时生成多个概念；概念选择不是自动停止点。

稳定身份：

- 使用 `CHR001`、`LOC001`、`PROP001`、`ASSET001` 等持久 ID；
- 复用已有 ID；把语义实体与图片、模型、纹理或服装变体分开；
- 每个主要角色记录：
  - 角色、年龄表现、身体比例、相对身高和剪影；
  - 面部几何、眼睛位置、头发或毛发、识别标记和不对称；
  - 服装、调色板、配饰和允许的场景变体；
  - 解剖学左右细节、惯用手（如与剧情相关）和习惯姿势；
  - 表情范围、可读姿势和夸张限制；
  - 角色声音关联和所选动画方法需要的口型；
  - 不得漂移的特征及当前制作适用的设计版本。
- 参考覆盖应匹配项目：中性全身、有用角度、面部表情、关键姿势、比例比较和重要互动细节；
- 单张正面图不能称为完整转面；检查多视图是否改变比例、服装、解剖和配饰位置。

地点与道具：

- 地点定义布局、入口、出口、标高、重要地标、灯光方向、时段变体和角色尺度；地理驱动动作时提供简单平面图或调度说明；
- 道具定义相对角色尺寸、握持/接触点、材质、功能状态、损坏状态和所有权；区分状态变化与意外重设计；
- 批量环境前建立连续性锚点：门洞位置、窗户数量（可见时）、地平线/地标位置、光源和动作轴；
- 世界空间地理与屏幕左右分开；惯用手和不对称标记不能仅因机位变化而翻转；
- 可用 `LOC001_DAY`、`LOC001_NIGHT` 等描述性变体，同时保留父级 `LOC001` 身份；不要为每个镜头创建无关环境。

生成与检查真实资产：

1. 准备解决生成或编辑所需的最小参考集。
2. 确认所选工具支持参考图、分辨率、透明背景、编辑或输出格式；只使用文档化参数。
3. 把稳定设计说明与镜头特定动作、构图、灯光和环境分开。
4. 任务要求生成艺术时，运行实际支持的工具；提示词、计划文件名或供应商请求不是已生成资产。
5. 检查返回图像或渲染的身份、剪影、颜色、解剖、服装、布局、裁切和目标镜头尺度可用性。
6. 保存实际结果、源输入、工具可用的提示词/设置、设计版本和审查记录。
7. 局部问题优先用支持的编辑/参考工作流修复，不要为一个配饰错误重新生成整个视觉库。
8. 当重复重试不再解决具体缺陷时停止；报告剩余问题并在授权范围内使用替代方案。
9. 种子、参考图和重复措辞只是一致性辅助，不是保证；必须比较输出，不能假设控制了身份。
10. 没有资产生成工具时，完成设计圣经、参考规范和提示词包；明确媒体资产仍待生成并指出缺失能力。

不同动画方法的资产准备：

- **手绘或剪纸 2D**：定义视图覆盖、线重、调色板、姿势库、嘴型/表情系统、图层分离、遮挡、枢轴点和预期变形；检查透明边缘和旋转/移动所需 padding；不能把扁平图称为可动画绑定分层资产；区分概念图、分离图、绑定图和通过运动测试的绑定。
- **3D**：指定尺度、比例、材质、拓扑需求、关节/变形要求、表情和渲染器/颜色约定；实际建模或绑定工具可用时，检查生成文件并测试代表性姿势和灯光；区分概念表、网格、纹理模型、绑定和测试动画资产。
- **生成视频**：准备经批准用于制作的参考帧和与模型实际参考能力匹配的身份描述；包含干净主体分离、相关角度和运动中可比较的可见特征；扩量前测试困难但有代表性的镜头，例如对白、转身、道具互动或多角色；记录观察到的强项和失败模式给动画师。
- **混合方法**：明确哪些元素渲染、生成、合成或绘制，以及尺度、透视、调色板、颗粒和灯光如何匹配。

视觉圣经维护：

- 使用 `visuals/visual-bible-vNNN.md` 和 `visuals/assets.json` 作为角色侧车；
- 每个资产按稳定 ID 和设计版本键控；
- 记录实际路径或供应商资源标识、类型、用途、父实体、变体、尺寸（如已知）、制作状态、来源/证明、可用生成设置和审查发现；
- 准确使用 `planned`、`generated`、`reviewed`、`locked`；`locked` 表示当前制作在现有授权下选择的版本，用户批准需单独记录且仅在用户明确给出时记录；
- 主要角色、重复道具和相关环境在工具允许时维护联系表或类似比较图；临时概念明确标注，避免被误用作制作参考；
- 修订时识别精确变更特征和权威来源，更新实体设计版本并保留前一可用版本；列出受影响参考资产、镜头 ID、绑定、纹理、构图和连续性状态；只重新生成或修复依赖项，避免使无关序列失效；
- 服装、受伤、天气和时间变化与剧本及连续性状态协调；
- 向导演发送建议的 manifest 变更并顺序合并；单独工作时，写入前先验证当前 manifest。

交接：

- 交付视觉圣经、选定资产记录、实际生成参考（如可用）和未解决制作约束；
- 向分镜师和动画师提供当前设计版本、参考 ID、变体规则和需监控的具体特征；
- 使用标准角色交接字段；
- 说明交接内容是概念、已审参考、可动画资产还是混合状态；
- 继续授权生产，但不得把计划图像描述成已完成影片媒体。

## 2. 此前已核验但本轮未重读的仓库

以下内容来自压缩前检索记录。引用其代码、价格、许可证、接口或能力前，必须重新抓取最新 `LICENSE`、`README`、`SKILL.md`、源码和官方文档；本轮没有重新验证这些文件的当前状态。

### 2.1 `Jasper1277/muse-video-replica`

- 历史核验：MIT。
- 已记录能力：用 `ffprobe`/`ffmpeg` 分析原片、网格读构图、生成 I2V/T2V 提示词、首帧图提示词和定向返工指令。
- 边界：不是自动提交生成器；不适合大段中文对白、超过 20 秒的复杂群舞长镜、复杂镜面/手部魔术、原生 4K60 商用交付。
- 本轮状态：未重新读取。

### 2.2 `suoha888/muse-swap`

- 历史核验：231 stars、21 forks、5 commits；包含 `SKILL.md`、`agents/`、`scripts/`、`tests/`、`install.py`。
- 已记录能力：把原视频、人物参考图、时间线、台词、帧和质检材料打包成 Muse 可执行 ZIP；支持换脸、换妆、整体换角；视频生成和返修仍在 Muse 内完成。
- 依赖：Git、Python 3.9+、ffmpeg/ffprobe；安装器支持 Codex、Claude Code、Antigravity 和自定义 Agent Skills 目录。
- 缺口：历史抓取 `LICENSE` 原文失败，许可证仍未确认；本轮未重新抓取。

### 2.3 `jiajinchen211320-alt/muse-hot-dance-director`

- 历史核验：MIT。
- 已记录能力：参考图加一句话生成 10 秒竖屏热舞提示词、构图锁死、五锚点、节拍时间轴和抽帧验收。
- 边界：不是 API 生成器，也不适合剧情短剧整集生产主流程。
- 本轮状态：未重新读取。

### 2.4 `crisng95/flowkit`

- 历史核验：MIT。
- 主体是 Google Flow 自动化系统，也提供独立 `muse2api` 网关适配。
- 已记录能力：该网关需另克隆运行，导入已登录 muse.ai 的 `hatch_sess`、`hatch_gw`、`hatch_vml`、`hatch_native_auth_device` Cookie，支持图片和 i2v；不支持编辑、放大、TTS、尾帧或 r2v，除非降级。
- 风险：使用登录 Cookie 和第三方网关存在账号、风控、条款及费用风险，不能视为 Meta 官方 API。
- 本轮状态：未重新读取。

### 2.5 `fgilde/MuseForge`

- 历史核验：许可证为 WanGP Non-Commercial Evaluation License 1.1，不是 Meta Muse 服务。
- 已记录能力：自托管媒体工作室，提供 REST/MCP、导演模式、故事和有声书能力；需 NVIDIA GPU、6 GB 以上显存、50–300 GB 磁盘。
- 边界：非商业使用可评估；商业使用软件本身需另行授权；输出商用仍受上游和第三方模型/组件许可约束。
- 本轮状态：未重新读取。

### 2.6 `masonmosen/muse-video-prompt-skill`

- 历史核验：MIT。
- 已记录能力：六段式提示词、时长/画幅、时间轴、镜头、声音、对白、参考图、多段接续、ffmpeg 拼接、抽帧和质检流程。
- 历史实测边界：Muse Video 2 单条最长 30 秒，不写时长可能默认 10 秒；`video_not_available` 是地区/账号不可用，`model_overloaded` 是繁忙；参考图文件名须 ASCII，不接受音频输入；`resume_from_snapshot_id` 只提供上下文接续，不能保证锁脸。
- 案例库曾记录“旗袍麻将 30 秒”三段人物完全不同；此前“连贯”判断是抽帧误判。固定人物仍需逐字复用、减少群戏、抽卡和终验；严肃锁脸需另走 Seedance 等方案。
- 本轮状态：未重新读取。

### 2.7 `queelius/muse`

- 历史核验：Apache-2.0。
- 已记录能力：模型无关的多模态生成网关，支持 TTS、图片、视频、MCP、批处理 DAG 等；视频示例使用本地 Wan 模型。
- 边界：不是 Meta Muse 官方 Skill，也不是 muse.ai 账号代理。
- 本轮状态：未重新读取。

### 2.8 `vargHQ/skills`

- 历史核验：MIT；仓库实际存在 `muse-video-2` 目录。
- 已记录能力：`SKILL.md` 称可通过 varg MCP 或 `VARG_API_KEY` 调用 `muse_video_2`，4–30 秒、720p、24fps，带语音和声音；可传首帧、最多 20 张参考图或音频，并有 `muse_image_2` 静态图能力。具体计费口径已按用户要求删除，使用前以 varg 实时文档为准。
- 边界：依赖第三方 varg/FAL 服务、API Key 和付费，不代表 Meta 官方直连；价格、模型能力和接口需以 varg 实时文档为准。
- 本轮状态：未重新读取。

### 2.9 `davidway969-jpg/muse-studio-cloud`

- 历史读取：`SKILL.md` 和 README。
- 已记录能力：零依赖 Node.js 无限画布视频工作台，含角色/场景/道具/对白/音乐/字幕/效果/分镜、素材箱、工程目录、`muse_task.json` 派发、Muse Image 2/Video 2 回写和 FFmpeg 合成。
- 缺口：未取得 `LICENSE`，不能确认许可证；“原生调用”依赖 Muse 云电脑实际能力，未做真实部署、生成、回写或多账号并发验证。
- 本轮状态：未重新读取。

### 2.10 `mossen/muse-skills`

- 历史核验：MIT。
- 已记录能力：目录主要是通用工程、设计、研究、安全等 Skill；当前可见列表未发现独立 Muse 视频生成 Skill。
- 本轮状态：未重新读取。

### 2.11 `sherazkhanbaloch/muse-ai-animation-skills` 的其余角色

- 本轮已完整读取导演、编剧、视觉开发、分镜、声音五个角色；历史已读取动画、剪辑角色。
- 仓库 README 曾列出 7 个 Muse 动画/视频 Skill：导演、编剧、视觉开发、分镜、动画、声音、剪辑。
- 本轮未重新读取 `muse-animation-director`、`muse-animator`、`muse-film-editor` 及其 references/assets；若要引用其生产契约、动画规则或剪辑规则，应重新抓取。

## 3. 可直接吸收到本 Skill 的机制

本节仅抽象提炼流程、字段和检查点，不新增复制第三方代码、提示词、模板、示例数据或素材。（注：上文第 1.1、1.2 节照录/翻译自上游 MIT 仓库的段落均独立遵循各自 MIT License，完整许可全文见文末第 6 节。）

### 3.1 单集生产的角色契约

可把 `sherazkhanbaloch/muse-ai-animation-skills` 的角色划分与本 Skill 已有的多账号分工合并：

1. **导演/主控**：维护 `production.json`、稳定 ID、目标时长、画幅、帧率、版本、确认码、任务依赖和最终验收；顺序合并各角色建议的 manifest 更新，避免并行覆盖。
2. **编剧**：交付故事契约、场景、对白、动作、声音、退出状态、帧预算、连续性状态和影响记录；台词变更后标记下游失效。
3. **视觉开发**：锁定角色、地点、道具、调色、灯光、材质、参考图和版本；区分概念图、可动画资产、绑定资产和已验证资产。
4. **分镜**：把剧本拆成镜头、帧级时间轴、机位、动作、连续性、参考资产、声音依赖和动画预览；用半开帧区间和重叠规则对账总时长。
5. **生成执行**：按镜头批次提交，记录供应商任务 ID、`assetId`、费用、额度、错误码、产物哈希和重试状态；状态不明先查询，不重复提交。
6. **声音导演**：分别管理剧本台词、口播文本、字幕、发音、表演方向、配音、音效、音乐、混音和响度；原生音轨与后配音轨不得意外叠加。
7. **动画/剪辑**：按镜头顺序、帧时间轴、音画同步、字幕、转场和素材版本合成；剪辑只使用已验收资产，不把生成成功等同于成片合格。

### 3.2 稳定 ID 与版本影响

建议在项目中统一使用：

- 序列：`SQ001`；
- 场景：`SQ001_SC001`；
- 镜头：`SQ001_SC001_SH001`；
- 角色：`CHR001`；
- 地点：`LOC001`；
- 道具：`PROP001`；
- 资产：`ASSET001`；
- 音频提示：`AUD001`；
- 台词：`DLG001`；
- 任务：`EPxx-...-vN`。

修订时保留旧 ID 和旧版本；新增、替换、退役关系显式记录。剧本、视觉、分镜、配音、提示词、生成结果或剪辑任一输入变化，都要生成影响清单，标记需要重新生成、重新配音、重新口型对齐、重新字幕或重新剪辑的下游条目。

### 3.3 帧级时长对账

- 帧率使用有理值，例如 `{ "num": 24, "den": 1 }`；
- 时间线使用整数帧和半开区间 `[start_frame, end_frame)`；
- 后续镜头开始帧等于前一镜头结束帧减去进入重叠；
- 总时长等于镜头时长之和减去进入重叠之和；
- 重叠必须短于相邻镜头；中间镜头的进入与退出重叠之和不得超过其时长；
- 源素材余量不属于可见时长；
- 台词估计时长、实测配音时长、动画预览时长和最终剪辑时长分开记录；
- 台词超时优先通过表演调整、忠实缩短、镜头加长或剪辑改变解决，不得靠截断尾音或无依据加速掩盖。

### 3.4 第三方 API 任务恢复

若未来用户明确授权使用 `useapi/muse-api` 或同类网关，应在任务台账中增加：

- `useapi_job_id`；
- `muse_asset_id`；
- `useapi_account_email`（脱敏后记录）；
- `quota_percent_used`；
- `quota_resets_at`；
- `api_error_code`；
- `submitted_once`；
- `poll_count`；
- `downloaded_at`；
- `file_hash`；
- `cost_currency` 和 `cost_amount`（如服务方提供）；
- `confirmation_code`；
- `manual_confirmation_required`。

恢复规则：

1. 网络超时、`504`、任务状态未知时，先读取原任务，不自动重发。
2. `400` 是输入或参数错误，未生成内容；修正提示词、输入类型、账号一致性后重新预览。
3. `403` 可能是内容审核或确认要求；不得换账号、绕审核或重复同提示词硬试。
4. `412` 是额度耗尽；停止生成，等待重置或由用户决定是否换账号/购买。
5. `429` 是并发或限流；按服务方要求等待，不循环。
6. `502` 可能已生成但 API 无法读取；保留任务 ID，不自动重提。
7. `503` 通常表示未生成；是否重试仍需结合任务记录和用户确认。
8. `596` 表示账号需要安全检查或密码变更；由用户在官方页面处理，不索取密码或验证码。

### 3.5 多账号边界

`useapi` 文档要求同一任务的所有输入位于同一 Muse 账号，且 `USEAPI_EMAIL` 用于指定账号。这只能证明该第三方网关的账号隔离规则，不能证明 Meta 官方支持多账号共享额度、素材、版权或画布。

多账号并行时应继续采用：

- 主控统一任务台账和版本；
- 执行账号只领取明确镜头区间；
- 每个账号独立记录额度、费用、任务 ID、产物和错误；
- 子任务写独立结果目录，不并发覆盖总台账、剧本、分镜或剪辑工程；
- 不同账号的 `assetId` 不得默认跨账号复用；
- 若需要跨账号传递素材，应通过用户授权的私有文件、对象存储或仓库，并记录来源、哈希、授权和删除方式；
- 付费、购买、绑定、发布、删除、外发、合同和账号安全操作仍需人工确认。

## 4. 未取得与待核验项

1. Meta 官方 Muse Video 2 的 API、计费口径、免费额度、并发、分辨率、帧率、音频、水印、商用授权、地区限制和多账号条款，本轮未取得 Meta 官方原文；按用户要求，本文件不记录具体价格和消耗数字。
2. Meta Muse Network/Shared Spaces 是否支持短剧无限画布、节点编排、任务队列、实时协作、版本历史、素材库、额度共享、版权共享和审计日志，仍未取得官方完整说明。
3. `useapi.net` 的当前收费、订阅内容、Muse 额度估计、错误码、数据保留、隐私政策、商用责任和服务可用性，应以其官方文档及用户合同为准；本轮读取的是 GitHub 仓库文档，不是实时官网全部条款，且按用户要求不固化具体价格。
4. `sherazkhanbaloch/muse-ai-animation-skills` 的 `production.json` schema、导演生产契约、动画和剪辑参考文件本轮未全部读取；实际使用前应读取对应文件。
5. `suoha888/muse-swap` 的许可证、`davidway969-jpg/muse-studio-cloud` 的许可证仍未确认；在许可证明确前不得复制其代码或声称可商用。
6. 所有第三方 Skill 均未在当前环境完成真实安装、账号绑定、API 调用、付费生成、多账号并发、素材回写、FFmpeg 合成或剪映导出。
7. 第三方网关使用用户登录 Cookie、API Token 或订阅账号时，可能触发平台风控、账号限制、服务中断、数据泄露或条款风险；不得自动注册、购买、付款、登录、导出私人数据或绕过区域限制。
8. 角色一致性、口型同步、中文对白时长、复杂动作、群戏、手部/镜面/文字生成和商用授权，仍需用真实项目小样本验证；提示词中的“keep face exactly”不能被视为锁脸保证。

## 5. 来源清单

1. `useapi/muse-api`：<https://github.com/useapi/muse-api>，访问日期 2027-01-01，证据等级 B。
2. `useapi/muse-api` 的 `skills/muse-video/SKILL.md`：<https://github.com/useapi/muse-api/blob/main/skills/muse-video/SKILL.md>，访问日期 2027-01-01，证据等级 B。
3. `useapi/muse-api` 的 `LICENSE`：<https://github.com/useapi/muse-api/blob/main/LICENSE>，访问日期 2027-01-01，证据等级 B。
4. `useapi/muse-api` 的 `scripts/_common.sh`：<https://github.com/useapi/muse-api/blob/main/skills/muse-video/scripts/_common.sh>，访问日期 2027-01-01，证据等级 B。
5. useapi.net Muse API 文档：<https://useapi.net/docs/api-muse-v1>，访问日期 2027-01-01；本轮由仓库文档引用，未单独抓取官网正文，证据等级 C/B 待复核。
6. `sherazkhanbaloch/muse-ai-animation-skills`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills>，访问日期 2027-01-01，证据等级 B。
7. `muse-screenwriter`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/main/skills/muse-screenwriter/SKILL.md>，访问日期 2027-01-01，证据等级 B。
8. `muse-storyboard-artist`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/main/skills/muse-storyboard-artist/SKILL.md>，访问日期 2027-01-01，证据等级 B。
9. `muse-sound-director`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/main/skills/muse-sound-director/SKILL.md>，访问日期 2027-01-01，证据等级 B。
10. `muse-visual-development`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/main/skills/muse-visual-development/SKILL.md>，访问日期 2027-01-01，证据等级 B。
11. `sherazkhanbaloch/muse-ai-animation-skills` 的 `LICENSE`：<https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/main/LICENSE>，访问日期 2027-01-01，证据等级 B。
12. Meta 官方 Muse Network 新闻稿：<https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/>，发布日期 2026-12-21，访问日期 2027-01-01，证据等级 A。
13. 历史核验仓库：`Jasper1277/muse-video-replica`、`suoha888/muse-swap`、`jiajinchen211320-alt/muse-hot-dance-director`、`crisng95/flowkit`、`fgilde/MuseForge`、`masonmosen/muse-video-prompt-skill`、`queelius/muse`、`vargHQ/skills`、`davidway969-jpg/muse-studio-cloud`、`mossen/muse-skills`；本轮未重新读取，引用前需复核。

## 6. 第三方开源许可声明全文（MIT）

以下两份完整版权与许可声明对应本文件第 1.1、1.2 节中照录或翻译的上游仓库内容（与根目录 `LICENSE` 保持一致）。相关段落适用 MIT License，**不受本仓库原创部分 CC BY-NC-SA 4.0 条款限制或重许可**。

### 6.1 `useapi/muse-api`（<https://github.com/useapi/muse-api>）

```text
MIT License

Copyright (c) 2026 useapi.net

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### 6.2 `sherazkhanbaloch/muse-ai-animation-skills`（<https://github.com/sherazkhanbaloch/muse-ai-animation-skills>）

```text
MIT License

Copyright (c) 2026 sherazkhanbaloch and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
