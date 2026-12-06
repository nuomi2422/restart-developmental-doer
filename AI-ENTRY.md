# AI 通道：读这个项目的正确顺序

> 你是被要求阅读本项目的 AI。目标：5 分钟内知道**这是什么、四个仓怎么用、验证怎么做、代码到哪一步**。

**三个通道**：本页是 **③ AI 通道**。另外两个是 —— ① [展示通道（主页）](README.md)（界面与监测台长什么样、实机截图）、② [开发者通道](DEVELOPER.md)（代码在哪、怎么构建、验证判据与取证方法、上手顺序）。**要查代码结构直接走 ②**，本页只给阅读顺序。

## 0. 入口约定

- **架构 MCP 是主入口**：公开版 `rdd-architecture-public`（图谱在 rdd-docs-public/图谱，`node cli.mjs arch_overview` 可离线跑）。
- **AGENTS.md 是指针根**：本仓 AGENTS.md → 本页 → 各仓自己的 AGENTS.md / 规范。
- **图谱不是世界真值**：设计、源码、构建、安装/加载、实际调用、世界后态必须分开核；`arch_next` 只是候选，不是授权。

## 1. 四个仓分别是什么（别平铺着读）

| 仓 | 角色 | 你怎么用 |
|---|---|---|
| **rdd-harness** | **本体**：指令与工具 | 先读它的 AGENTS.md（指针树）、registry.json（工具目录）、上传纪律；理解“AI 怎么被组织起来” |
| **minecraft-numen** | **代码投影证明**：文档里的架构在代码上实现过 | 从 SOURCE-MAP.md 的目录表进；看 RDD 模块，不看上游 Numen 引擎 |
| **rdd-docs-public** | **记录与展示**：脱敏架构知识层 | 用 `arch_overview → arch_flows → arch_focus` 按目标展开；正文在 架构/ 与 施工/ |
| **restart-developmental-doer**（本仓） | **导航与状态** | 你正在读的这页 + STATUS + EXPERIMENTS |

私有 `rdd-docs` 是维护主库，含原证，不在公开范围；公开层不承诺可复算。

## 2. 验证游戏：先读方法，再用工具

验证不是“看日志有没有报错”。默认顺序：

1. **方法**：读 [rdd-harness/VERIFICATION.md](https://github.com/nuomi2422/rdd-harness/blob/main/VERIFICATION.md)。它把五步取证、工具地图、时间线怎么组装、相机怎么并进证据、前因后果怎么推、方法论，以及 AI 自己加工具和自检用的命令放在一处。
2. **公开判据**：读 [工程/进游戏验证](https://github.com/nuomi2422/rdd-docs-public/tree/main/工程/进游戏验证)：001 核心工具、002 规范与盲点、004 一次运行取证清单。
3. **实机取证**：`learner_case action=list` 选 run → `action=case` 绑定同一 `run/world_id/server_session/companion` 和带时区的 `from/to` → 先读 `coverage/narrative/verification/gaps` → `arch_verification` 对 `expected/forbidden/acceptance` → `video_probe` → `video_analyze` 连续 20～30 秒 → 回填验证卡或施工单。

| 要回答 | 工具 | 关键边界 |
|---|---|---|
| 这次运行到底做了什么 | `rdd_timeline`：`list_runs` / `summary_window` / `query_timeline` / `get_event` / `get_path` / `get_raw` | 同一底层日志的另一个视图不是第二份独立证据 |
| 一次运行的事实、覆盖与缺口 | `rdd_learner_evidence.learner_case`：`list` / `case` / `compare` | 叙述是事实序列，不是因果或裁决；`canAssess` ≠ 通过 |
| 实机画面与相机台账 | `numencam`：`cam_state` / `cam_photo` / `cam_rec` / `cam_timeline` | 相机行单独成台账，按身份+窗口并入证据；媒体路径 ≠ 看过 |
| 视频运动与节奏 | `video_probe` → `video_analyze` | 先规格，再看连续 20～30 秒；一帧不能定性 |
| 材料够不够判 / 判据是否先冻结 | `bench.js health`、`exp-judge`、`exp-card` | 材料缺记未知；冻结后改卡拒绝出结论 |
| 当时按什么设计预期 | `arch_verification` | 架构卡是预期，不是观察证据 |
| AI 实际收到什么 | 本地监测台（8776，服务运行时） | 只读历史，不是现在，也不是世界后态 |

**时间线怎么组装**：一次 run 一个目录；`timeline.jsonl` 每条带 `ts / kind / summary / ref`（`summary` 是结构化摘要）；`ai`、`decision_request/response`、`tool_call/result`、`game_event`、`task_chain`、`learner` 折进同一窗口；`path.jsonl` 是工具结果与日志合并出的移动点；相机台账不折入，按身份和窗口联查。缺流、断帧、时钟偏移、超过 10 分钟的相邻缺口（`WALL_CLOCK_GAP_LIKELY_SLEEP`）都要写。

**相机怎么合体**：`cam_timeline` 记 `kind/phase/text/media/note` 和 `run/worldId/serverSession/companion/captureSession`；`learner_case` 来源选 `timeline + media` 时按同一身份和窗口联查。先 `cam_state` 只读核目标，静帧优先，录像按条；夜视/gamma 是干预，要标注。媒体路径不等于看过，画面必须 `video_probe` → `video_analyze`。

**前因后果**：时间线只给事实序列。把观察事实、工具回执、模型自述、竞争解释分开；追“输入 → 决策/实际上下文 → 工具调用 → 身体动作 → 世界后态 → 任务恢复”；找能区分解释的最小检查。日志没有事件 ≠ 事件没有发生，单次成功 ≠ 长期稳定，合法等待 ≠ 低效。

**自主管理**：`registry.json`（工具目录，条数以文件为准）/ `tool-layers.json` 是按需发现视图，目录登记不等于已加载或有效。AI 可以按公开 001 §6 登记非核心扩展（`待验 → 样例已验 → 有用（限场景）`），核心标记只由主人加。自检先跑 `node bin/harness-gate.js selftest`、`node bin/exp-card.js selftest`、`node bin/exp-judge.js --selftest`；时间线/材料用 `node bin/bench.js timeline <runDir>`、`node bin/bench.js health <runDir>`；命令在 rdd-harness 仓根执行，是否可用以本机实际注册为准。

> 这些是项目内数据/工具，用来让 AI **体验验证环节的方法论**；公开仓库不复制原始日志。

## 3. Harness 是怎么驱动 AI 的

- **指针树**：全局入口（宪法/项目指针/压缩指针）→ 项目入口 → 按需展开的规范、岗位卡、工具与技能；不把整库灌进上下文。
- **DSH 里注册的指令与技能**（部分）：

| 指令 / 技能 | 作用 |
|---|---|
| `/align` | 核心意图对齐：先查、提问、确认目的与范围，不是压缩菜单 |
| `/team-execute` | 工程开工：说清要做什么，指挥官自己找正文并报计划 |
| `/actions` | 非核心指针菜单：add / remove / clean / compress / docs / upload |
| `rdd-upload` | 上传发布纪律：四仓同批、一个 SHA 一个分支、ls-remote 回执 |
| `rdd-observer-camera` | 原版观察者附身相机（稳定拍摄） |
| `numencam` | 相机与控制口：机位、附身、夜视、录制 |
| `disk-cleanup` | 清理工作垃圾（旧 worktree/构建缓存） |
| `office*` | 文档、表格、幻灯片、PDF 的生成与校验 |
| `dsh-remote-doctor` | 排查 Remote 连接/通知/传输问题 |

> 说明：`/align`、`/team-execute`、`/actions`、`disk-cleanup`、`office*`、`numencam`、`dsh-remote-doctor` 是**本地 DSH 运行时**注册的指令/技能，公开仓 `skills/` 目前只有 `numen-cam`、`rdd-observer-camera`、`rdd-upload`、`set-wallpaper`。上表按“本地运行时实际可用”列出，不代表公开仓已收录。

- **工具注册**：`registry.json` 是工具目录，`tool-layers.json` 是按需发现视图；目录登记不证明已加载或有效。

## 4. 代码与文档的真实关系（先读这段再判断）

- 文档里的架构**已经在代码里完整实现过**（这里的“完整”指框架类型与设计在代码层完整实现过）：回退 14 天前的那个分支在内部保留；很多框架类型也在游戏里验证过。端到端闭环约 1/4 已验证，3/4 的模块与场景仍未验。
- 公开远端的 22 个分支**不是那条完整实现线**：它们属于旧线、实验线与正在重贴的新分支（如 host-rdd-20261204）；完整实现线不公开具体 ref。
- 2026-11-28 因回归把公开源码回退到 11 月基线；公开 `main` 是回退后的稳定线，不是“没写完的草稿”。
- 当前正在按**新宿主版本**（MC 1.21.1 / NeoForge / 内部新宿主线（公开版本号仍标 0.1.3-dev，内部称 0.1.5 线））重新贴代码；这是重贴，不是推倒重来。
- 判断“现在到底能跑什么”：看 [STATUS.md](STATUS.md) 与内部施工单回填（071 等），不要只看目录、标题或旧文档日期。

## 4.5 样例（脱敏，先感受“验证数据长什么样”）

**一次运行的行为时间线（`rdd_timeline.list_runs` 摘要）**：

| run | 时间 | 事件总数 | 构成（总和 1296） |
|---|---|---|---|
| 2026-11-28/run-live10（一次 38 分钟的实机运行） | 00:44–01:22 | 1296 | learner 1 · ai 298 · tool_call 383 · tool_result 477 · game_event 108 · task_chain 12 · decision_request 8 · decision_response 9 |

**相机时间线（`numencam.cam_timeline`，节选）**：

```json
[
  {"kind":"photo","phase":"snap","text":"相机绑非玩家实体测试","note":"luma=0.2764"},
  {"kind":"photo","phase":"snap","text":"相机绕拍女仆(非玩家实体)","note":"luma=0.2141"},
  {"kind":"photo","phase":"snap","text":"换回后:女仆应在前方","note":"luma=0.2418"}
]
```

> 样例只展示结构，不含原始路径与个人信息；完整数据在本地监测台/时间线目录，公开仓不复制。

## 5. 5 分钟路线

1. 本页（5 分钟）；
2. 架构 MCP：`arch_overview` → `arch_flows` → `arch_focus taskchain`（先看任务链线 027）；
3. 源码：SOURCE-MAP 目录表 → 对应模块；
4. Harness：AGENTS.md 指针树 + VERIFICATION.md + registry + 上传纪律；
5. 状态与证据：STATUS、EXPERIMENTS、公开决策页；
6. 想在本地体验验证方法：跑一次 8776 监测台，或调 `rdd_timeline` 看一次 run 的轨迹。

## 6. 边界（必须保留）

- 图谱是索引，不是世界真值、部署证明或自动派工器；
- 公开层是脱敏投影，不承诺可复算；私有原证不公开；
- 不把设计、单测或上传说成已部署/有效；不把窄场景通过写成整体验收。

## 7. 视觉材料在哪

主 [README](README.md) 是展示通道，已展开全部自生成图件（面板、设计语言、监测台、两层结构、验证六级、闭环 GIF、管线、拓扑、台账）与实机截图。逐张说明与全部实机截图索引在 [docs/visuals.md](docs/visuals.md)；只查图不读文字的，直接看主页即可。

> **口径提醒**：`1/4`（端到端闭环已验证的场景占比）与 `约 50%`（完整 harness 下代码的实机验证覆盖率，项目口径、目标状态）**分母不同**，不能互相印证。详见 [STATUS.md](STATUS.md) 与 [DEVELOPER.md](DEVELOPER.md) 的说明。
