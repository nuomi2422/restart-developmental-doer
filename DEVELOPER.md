# 开发者通道：要把项目当代码看，走这里

<p align="center">
  <img src="assets/banner-strip.svg" alt="RDD · Restart Developmental Doer — 本体是 AI 自主管理大型项目的工程 harness，Minecraft 是它的压力测试场" width="100%">
</p>

> 面向**要读代码、改代码、评估它靠不靠谱**的人。页面尽量少图、多字、给具体路径。
> 只想看界面长什么样 → [展示通道（主页）](README.md)。

## 0. 先定位，再动手

**本体是「AI 自主管理大型项目」的工程 harness；Minecraft 是它的压力测试场。** 游戏内的生存与建造只是证据来源；真正要交付的是方法论（验证分级、证据边界、记录纪律）。

分工三层，看清就不会误读「自主」：

- **人** = 架构师 + 授权者 + 最终验收；
- **AI** = 执行层：拆批、写码、验证、集成、记录；
- **「自主」指执行层自主，不是「人不管」。**

### 四个仓怎么分工（别平铺着读）

| 仓 | 角色 | 你怎么用 |
|---|---|---|
| [rdd-harness](https://github.com/nuomi2422/rdd-harness/tree/main) | **本体**：指令与工具 | AGENTS.md 指针树、`registry.json` 工具目录、上传纪律；理解「AI 怎么被组织起来」 |
| [minecraft-numen](https://github.com/nuomi2422/minecraft-numen/tree/main) | **代码投影证明** | 从 [SOURCE-MAP.md](SOURCE-MAP.md) 的目录表进；看 RDD 模块，不看上游 Numen 引擎 |
| [rdd-docs-public](https://github.com/nuomi2422/rdd-docs-public/tree/main) | **记录与展示**：脱敏架构知识层 | `arch_overview → arch_flows → arch_focus` 按目标展开；正文在 架构/ 与 施工/ |
| **本仓**（restart-developmental-doer） | **导航与状态** | 你正在读的这页 + [STATUS.md](STATUS.md) + [EXPERIMENTS.md](EXPERIMENTS.md) |

私有 `rdd-docs` 是维护主库，含原证与全部原始日志，**不在公开范围**；公开层是脱敏投影，不承诺可复算。

> 门面仓**没有源码**。本仓 `archive/` 是 2026 年 9–10 月的旧快照与历史工程目录，不是当前实现；当前游戏代码在 minecraft-numen/main。

## 1. 代码在哪：真实目录结构

源码仓 `minecraft-numen/main` 是 Gradle 多模块工程。`settings.gradle` 里的模块划分（这是实际存在的，不是规划）：

| 模块 | 性质 | 说明 |
|---|---|---|
| `core`（common/fabric/neoforge） | 模组本体 | 依赖 `api`，`api` 依赖 `ai`；不经 Maven 中转 |
| `api`（common/fabric/neoforge） | 引擎层 | 原为独立仓，后合入；含 client 侧源码集 |
| `ai` | LLM 连接层 | **纯 JVM**，与 MC 版本无关；用 JDK 内置 `HttpClient` + Gson，不引第三方 HTTP SDK |
| `ui` | 客户端 UI | `client/ui` + `client/ui/widget`；含 `NumenTheme`/`NumenStyle`/`TextWrap`/`TextClip`/`TokenFormat` 等 |
| `rdd-core` | 任务链核心 | **宿主无关**（不依赖 MC/Numen）；子包 `api`/`core`/`fact`/`fail`/`policy`/`replan`/`side{death,recovery,sleep}` |
| `world-state-core` | 世界状态核心 | 宿主无关；统一观测契约 + 内存存储 + 时效/覆盖规则 + 读/刷服务 |
| `settlement-core` | 基地设施核心 | 宿主无关；模块化地基网格 + 设施注册表 + 位置保护规则 + 三层验收 |
| `experience-core` | 经验记忆核心 | 宿主无关 |
| `maid-link-core` | 联动接口 | 宿主中立**可选**；尚未装生产适配器 |
| `plugins/*` | 联动模块 | `acx`（AC 执行层新代）`camera`（客户端相机）`learner`（学习）`rdd` `settlement` `worldstate` `selfcompile` `ysm` `tlm` |

**为什么有一堆 host-agnostic 的 `*-core`**：它们不依赖 Minecraft 运行时，所以 **JUnit 可以在本仓离线跑**；插件模块缺整套 MC 测试运行时，单测跑不起来 —— 这是当初刻意拆分的理由，别把它们合并回去。

### 版本与构建

源码仓 `gradle.properties` 当前配置：Minecraft `1.21.1`、Java `21`、NeoForge `21.1.233`、Fabric `0.116.7+1.21.1`、项目版本 `0.1.3-dev`、group `com.dwinovo.numen`。

构建命令（源码仓实际使用）：`./gradlew :core:fabric:build` 或 `./gradlew :core:neoforge:build`。

> ⚠️ **这些是源码配置，不等于「新机一条命令跑通」。** 门面这边没有在干净新机器重做编译/安装验证，所以任何构建产物都不标「已验」。不要混不同提交的核心与插件，不要在已有重要存档上试未知组合。

### 怎么找代码

`SOURCE-MAP.md` 是仓库地图（哪个仓、哪个分支）。注意：**`api/core/ai` 是底座与接缝**，RDD 的业务模块在 `rdd-core` / `plugins/*` / `*-core`。别从本门面的 `archive/` 复制代码——那是旧线。

## 2. Harness 怎么驱动 AI

- **指针树**：全局入口（宪法 / 项目指针 / 压缩指针）→ 项目入口 → 按需展开的规范、岗位卡、工具与技能。不把整库灌进上下文。
- **工具注册**：`registry.json` 是工具目录（当前 85 条，`version 2`），`tool-layers.json` 是按需发现视图。**目录登记不证明工具已加载或有效。**
- **验证入口**：AI 和开发者走同一套 —— 先读 [rdd-harness/VERIFICATION.md](https://github.com/nuomi2422/rdd-harness/blob/main/VERIFICATION.md)，再按 `工程/进游戏验证` 的判据取证；AI 不靠“工具返回成功”签字，见 §3。
- **门禁**：现只剩两项固定 —— `preflight` 的 **DEPLOY**（目标实例部署与包件）与 `postflight` 的 **RECORD**（本次文档质量）。旧的 workflow/role/timer/commit/index 门禁已退役。
- **角色**：`commander`（指挥官，掌握意图与验收）、`worker`（主干活，主工兼集成与唯一受管部署）、`learner`（外部学习）、`thinker`（思考者，低频架构决策）、`scout`（监督者，仅故障恢复）、`executor`（执行者）。角色只选择适用检查，**不放宽判据**。
- **环境**：MCP 端口 `8765`（`8766` 已停用）、监测台 `8776`；`RDD_ROOT` 可覆盖路径根锚点。

### 本地 DSH 运行时注册的指令 / 技能

| 指令 / 技能 | 作用 |
|---|---|
| `/align` | 核心意图对齐：先查、提问、确认目的与范围，不是压缩菜单 |
| `/team-execute` | 工程开工：说清要做什么，指挥官自己找正文并报计划 |
| `/actions` | 非核心指针菜单：add / remove / clean / compress / docs / upload |
| `rdd-upload` | 上传发布纪律：四仓同批、一个 SHA 一个分支、`ls-remote` 回执 |
| `rdd-observer-camera` | 原版观察者附身相机（稳定拍摄） |
| `numencam` | 相机与控制口：机位、附身、夜视、录制 |
| `disk-cleanup` | 清理工作垃圾（旧 worktree / 构建缓存） |
| `office*` | 文档、表格、幻灯片、PDF 的生成与校验 |
| `dsh-remote-doctor` | 排查 Remote 连接 / 通知 / 传输问题 |

> 公开仓 `skills/` 目前只有 `numen-cam`、`rdd-observer-camera`、`rdd-upload`、`set-wallpaper`。上表按「本地运行时实际可用」列出，**不代表公开仓已收录**。

## 3. 验证判据：完成只认世界后态

**源码 → 测试 → 构建 → 安装 → 实际调用 → 世界后态。** 前五级都只是必要条件：工具返回成功 **≠** 游戏目标完成。公开仓的每个结论都要能指回这一串的某一级；**指不回去的写「未验证」，不写「已完成」。**

### 一次验证怎么走

1. **定判据与反例**：预期、禁止、允许例外；先冻结再跑。
2. **选运行与身份**：`run / world / session / companion` 与带时区的时间窗。
3. **取同窗证据**：`learner_case`（`timeline / media / state / tools / context / taskchain`），先读 `coverage / narrative / gaps`。
4. **对架构预期**：`arch_verification` 的 `expected / forbidden / acceptance`；架构卡不是观察证据。
5. **看画面**：`video_probe` → `video_analyze` 连续 20～30 秒；媒体路径不等于看过。
6. **回填**：只写 通过（限范围）/ 失败 / 证据不足 / 未验 / 待复验。

完整方法、工具命令、时间线组装、相机合体、因果推理与 AI 自己加工具的规则见 [rdd-harness/VERIFICATION.md](https://github.com/nuomi2422/rdd-harness/blob/main/VERIFICATION.md)。公开判据与盲点见 [工程/进游戏验证](https://github.com/nuomi2422/rdd-docs-public/tree/main/工程/进游戏验证)：001 核心工具、002 规范与盲点、004 一次运行取证清单。

边界：时间线是事实序列，不是因果；`canAssess` 只表示有证据可看；日志没有事件 ≠ 事件没有发生；单次成功或单测数量不证明长期稳定。

配套判据文档：[通用验证经验](https://github.com/nuomi2422/rdd-docs-public/blob/main/入门/001-测试与实际生效摘要.md)。

### 两个百分比不是一回事（最容易读错的地方）

- **1/4** = 端到端闭环**已验证的场景占比**，分母是**场景**，是**当前实测**；
- **约 50%** = 完整 harness 下**代码的实机验证覆盖率**，分母是**代码模块**，指**重构后的目标状态**，不是当前实测。

两者分母不同，**不能互相印证**，也不能拿 50% 说端到端验了 50%。统一口径见 [STATUS.md](STATUS.md)。

### 已知的结构性缺口（故意没做，不是忘了）

`registry.json` 的 `knownGaps` 里记着这类洞，每次审计都必须渲染出来，免得将来考古把「某组全绿」误读成地基完整。两条代表：

| ID | 缺什么 | 后果 |
|---|---|---|
| `G3e-2` | `SafePoint` 契约与 `TaskChain` 冻结闸已完成且单测全绿，但**宿主侧一行未写**（唯一「身体空闲」判据的 issuer、epoch 递增接线） | 结构变更时身体是否停着这层保护是空的；换链可能在动作跑一半时发生 |
| `C1C3-selfreport` | 现有 MCP 调用账本只覆盖部分工具，原生 ACP 轨迹不在同一账本 | 缺记录只能标 UNKNOWN，不能据此放行或判停工 |

## 4. 公开知识层怎么查

`rdd-docs-public` 是私有主库 `rdd-docs` 的脱敏改写摘要，不含全部原始回执。

- **图谱**（`图谱/`）：`node cli.mjs arch_overview` / `arch_flows` / `arch_focus taskchain`。当前规模 —— **53 节点 / 128 关系 / 42 条决策**，架构版本 `architecture-v8`。图谱是**索引**，不是世界真值、部署证明或自动派工器；`arch_next` 只是候选，不是授权。
- **架构正文**（`架构/`，27 篇）：按目标挑着看，别通读。关键几篇：`027-任务链线`、`026-学习线`、`019-ACX模块`、`008-WorldState模块`、`030-UI组件模块`、`006-Harness模块`。
- **施工 / 决策 / 工程**：施工页看验证顺序，**别把计划当已运行证明**；`工程/` 下有回归、旧债、踩坑、进游戏验证、退游戏清单。
- **术语**：`术语/001-术语表.md`。

## 5. 想动手，先按这个顺序

1. 读本仓 [SOURCE-MAP.md](SOURCE-MAP.md) + 源码仓 `AGENTS.md` 指针树，确定入口；
2. 看公开架构对应篇（027/019/008/026 起），确认你改的东西在设计里是什么位置；
3. 跑 `node cli.mjs arch_overview` 拿当前索引，对照代码真实状态；
4. 要进游戏验证 → 按 `工程/进游戏验证` 的指针走；**完成只认世界后态**；
5. 改完按 [CONTRIBUTING.md](CONTRIBUTING.md) 提交：说明改了什么、为什么、来源、许可与验证方式，**区分设计与已实现/已验证的行为**；
6. 发布走 `rdd-upload` 纪律：四仓同批、一个 SHA 一个分支、`ls-remote` 回执。

### 上手自查

只想看导航入口是否齐全（不编译、不联网、不启动游戏）：

```bash
git clone --branch master --single-branch https://github.com/nuomi2422/restart-developmental-doer.git rdd-overview
cd rdd-overview
node tools/check-entry.cjs
```

期望 `issues: []`、退出码 0。它只检查本地阅读入口，**不证明游戏能力**。

### 贡献纪律

- 新提交用 **DCO 1.1**：`git commit -s`，签名是你自己的 —— 见 [DCO](DCO)。
- 根 LICENSE 是 MIT，**不整体改挂 LGPL / AGPL**；带独立许可的文件保留各自许可。
- 不塞密钥、私有日志、个人对话、游戏存档；链接与分支名自查。
- 不因为「修文档」去跑旧游戏命令或门禁。

## 6. 现在到哪一步了

阶段：**长程自主任务框架的准备开发与组合验证**，不是完成的玩家发行版。

- 框架类型与架构**已在代码层完整实现过**（指「框架类型与设计在代码层完整实现过」）；当前按资源约束管理范围 —— **harness 与验证链路优先，游戏内 runtime 放缓**。
- 端到端闭环约 **1/4** 已验证，**3/4 的模块与场景仍未验**。
- 正在为新宿主版本（MC 1.21.1 / NeoForge / 内部新宿主线，公开版本号仍标 `0.1.3-dev`）把游戏内实现重新迁回项目仓库：**重贴 + 模块化重构，不是推倒重来**。旧线冷冻保留在内部，公开层继续是脱敏投影。
- 源码曾因重大回归回退到约 14 天前基线；harness 层与文档仓没这个问题，不随源码回退。

**模块级状态**（设计有起点，组合未验）：

| 部分 | 已有公开起点 | 仍需要证明 |
|---|---|---|
| 任务链与监督 | 源码有任务宿主、主支日常与相关监督机制 | 多任务实际送达和选择、损失后正确重排、正常等待不误催与真断链恢复的完整组合 |
| AC 与动作 | Runner、注册工具、版本机制和部分候选 | 世界参数直读、计算/分支/临时组合、并行检测、抢占后重评和产出反馈的通用接线 |
| 世界与长期资产 | 观测、时效、资产读取等部分机制 | 规划与执行持续拿到同源新鲜信息、长期地图与变化后的正确失效/展开 |
| 学习与 skill 组装 | 部分目录和正文交付已有历史记录 | 自然采用、准确调用归属、世界效果与修订/撤回闭环；**看到正文不算学会** |
| 工程与发布 | 多仓已分工 | 工具存在不证明所有机器/所有任务都能自主跑完；旧快照不代表已部署版本 |

更细的拆解见 [STATUS.md](STATUS.md)；长程实跑的可引事实与缺口见 [EXPERIMENTS.md](EXPERIMENTS.md)。

## 7. 边界（必须保留）

- 图谱是索引，不是世界真值、部署证明或自动派工器。
- 公开层是脱敏投影，**不承诺可复算**；私有原证不公开。
- 不把设计、单测或上传说成已部署 / 有效；不把窄场景通过写成整体验收。
- `archive/` 是旧快照；不因为它更新过就以为当前实现变了。
- 本仓**不是 API 库**，不整体改挂 LGPL / AGPL。

## 8. 其他页面

- [展示通道 · 主页](README.md)：项目定位、界面与监测台视觉、实机截图。
- [AI-ENTRY.md](AI-ENTRY.md)：给 AI 的阅读顺序（架构 MCP 驱动、验证数据预览、5 分钟路线）。
- [REVIEWER.md](REVIEWER.md)：审核员五问导读。
- [GLOSSARY.md](GLOSSARY.md)：十个词看懂项目。
- [QUICKSTART.md](QUICKSTART.md)：第一次来怎么读。
- [图集 docs/visuals.md](docs/visuals.md)：全部视觉材料与实机截图一览。
- [data-samples/](data-samples/README.md)：一次完整运行的时间线、监测台/相机抽样与 61 秒实机录屏，附校验和。

## 9. 门面图件怎么维护

本仓 `assets/` 下的 SVG 与 GIF **是生成物**，源在 [tools/figures/](tools/figures/README.md)。改图请改生成脚本后重新生成，不要直接改 `assets/` 里的文件。

```bash
cd tools/figures
python3 gen.py            # 9 张主图 + banner.svg
python3 gen_strip.py      # banner-strip.svg
python3 gen.py --check    # 只校验：assets 与生成器是否仍一致（不一致退出码 1）
python3 preview.py        # 本地预览 README 排版
```

`tools/check-entry.cjs`（门面入口自检）已内置图件一致性校验，改完图跑一次它就够。
`assets/images/` 下的 PNG 是实机截图，没有脚本源，需重新实机抓取。

两条硬规则：图里放不了可点击链接（GitHub 用 `<img>` 渲染 SVG，内部 `<a>` 会被过滤），所以指针一律用**编号**表达、由 README 正文给出**同号**跳转链接；改图增删指针编号时，README 正文里的链接要同步改。
