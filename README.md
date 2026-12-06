<p align="center">
  <img src="assets/banner.svg" alt="RDD · Restart Developmental Doer — 本体是 AI 自主管理大型项目的工程 harness，Minecraft 是它的压力测试场" width="100%">
</p>

# RDD · Restart Developmental Doer

**本体是一个「AI 自主管理大型项目」的工程 harness；Minecraft 是它的压力测试场。**

多个 AI 在单人架构师的指令、门禁与记录下，管理一个真实的大型代码项目（就是这个源码仓）。Minecraft 用来检验长程自主执行靠不靠谱 —— 随机、惩罚重、可观测、可回放。**游戏内的生存与建造只是证据来源；方法论（验证分级、证据边界、记录纪律）才是要交付的东西。**

## 三个通道 · 按你的身份选一个

<p align="center">
  <img src="assets/entry-map.svg" alt="入口导览：你是谁？三条通道从一条横线分叉下来，分别是 ① 展示通道（你在这一页）、② 开发者通道（DEVELOPER.md）、③ AI 通道（AI-ENTRY.md）" width="100%">
</p>

<table>
<tr>
<td align="center" valign="top"><img src="assets/entry-arrow-1.svg" alt="指向下面这一格" width="220"><br><a id="showcase"></a><strong>① 展示通道（本页）</strong><br>界面与监测台长什么样、实机跑出来是什么样。<br><strong>正常玩家、只想看东西长什么样的，就停在这一页就够了。</strong></td>
<td align="center" valign="top"><img src="assets/entry-arrow-2.svg" alt="指向下面这一格" width="220"><br><a id="dev"></a><strong>② 开发者通道</strong><br>真实目录结构、构建配置、Harness 怎么驱动 AI、验证判据与取证方法、上手顺序。<br><a href="DEVELOPER.md"><strong>→ DEVELOPER.md</strong></a><br><strong>给开发者的话：这一页只是设计与展示，不是用来了解项目具体设计的</strong> —— 想看代码在哪、怎么构建、判据是什么、现在到哪一步，走 ② 开发者通道。</td>
<td align="center" valign="top"><img src="assets/entry-arrow-3.svg" alt="指向下面这一格" width="220"><br><a id="ai"></a><strong>③ AI 通道</strong><br>给 AI 助手的阅读顺序：架构 MCP 驱动、四仓角色、验证工具与方法入口、指令与工具表、5 分钟路线。<br><a href="AI-ENTRY.md"><strong>→ AI-ENTRY.md</strong></a><br><strong>有 AI 助手的话，先让它走 ③ 读完，再回来自己看。</strong></td>
</tr>
</table>

## 五个问题（30 秒）

| 问题 | 回答 |
|---|---|
| 这是什么 | AI 自主管理项目的工程 harness；Minecraft 是压力测试场 |
| 凭什么信 | 验证六级证据 + 可查记录 + 公开架构 MCP；长程实跑见 [实验摘要](EXPERIMENTS.md) |
| 到哪了 | 外置 harness 已跑；游戏内单步/多步任务链已跑通；端到端闭环约 1/4 已验证，3/4 的模块与场景仍未验 |
| 卡在哪 | 长线 AI 缺代价/身体/时间感；外置 harness 的指令与工具会腐烂；时间与费用不足 |
| 要什么 | 模型额度、Agent 可靠性方向的反馈、少量算力与存储；判据见 [REVIEWER.md](REVIEWER.md) |

## 这是什么（三句话）

1. **本体**：让多个 AI 在单人架构师的指令、门禁与记录下，管理一个真实的大型代码项目。
2. **试验场**：Minecraft —— 用来检验长程自主执行靠不靠谱。
3. **副产物**：游戏内的生存与建造只是证据来源；方法论才是要交付的东西。

## 两层结构

<p align="center">
  <img src="assets/two-layers.svg" alt="两层结构图：外置 harness 是本体（指令树、多模型分工、单人架构师授权验收）；游戏内 runtime 是压力测试场；右侧是验证六级证据链" width="100%">
</p>

**图上标号** ① [指针树与分工](#harness) · ② [验证六级](#verify) · ③ [游戏内跑过什么](#runtime)

- <a id="harness"></a>**① 指针树与分工** —— 不把整库灌进上下文：全局入口（宪法 / 项目指针 / 压缩指针）→ 项目入口 → 按需展开的规范、岗位卡、工具与技能。多个模型在里面分工：架构决策、实现、验证、集成、记录。
- <a id="verify"></a>**② 验证六级** —— 贯穿两层，见下节。
- <a id="runtime"></a>**③ 游戏内跑过什么** —— 无 OP、无创造、无外挂；随机、饥饿、怪物与死亡惩罚。完成只认世界后态。

## 凭什么信：完成只认世界后态

<p align="center">
  <img src="assets/verify-levels.svg" alt="验证六级证据阶梯：源码 → 测试 → 构建 → 安装 → 实际调用 → 世界后态，完成只认最后一级" width="100%">
</p>

**源码 → 测试 → 构建 → 安装 → 实际调用 → 世界后态。** 前五级都只是必要条件：工具返回成功 ≠ 游戏目标完成。公开仓的每个结论都要能指回这一串的某一级；指不回去的，写「未验证」，不写「已完成」。

配套的可查记录：[决策记录](https://github.com/nuomi2422/rdd-docs-public/tree/main/决策)、[施工结果卡](https://github.com/nuomi2422/rdd-docs-public/tree/main/施工)、上传回执（逐仓 SHA）、[实验摘要](EXPERIMENTS.md)。公开可跑的索引在 rdd-docs-public 的[图谱](https://github.com/nuomi2422/rdd-docs-public/tree/main/图谱)，`node cli.mjs arch_overview`。

## 游戏内怎么运转：一条闭环

<p align="center">
  <img src="assets/loop.gif" alt="数据闭环流动动画：世界观测 → 有界计算与存储 → 读取与检索 → 任务与动作 → 世界结果 → 学习反馈" width="100%">
</p>

<p align="center">
  <img src="assets/pipeline.svg" alt="数据路线图：世界观测 → 有界计算与存储 → 读取与检索 → 任务与动作 → 世界结果 → 学习反馈" width="100%">
</p>

**图上标号** ① [看世界](#watch) · ② [看真实结果](#result) · ③ [验收边界](#boundary)

1. <a id="watch"></a>**看世界** —— 取得自己、附近环境与已知基地资源的可靠状态，并区分**当前 / 过期 / 未知**。不知道就说不知道，不用旧数据冒充现在的。
2. **选任务和方法** —— 规划长期目标；执行者按现场选择主线、支线或日常任务，并能说明为什么。
3. **组合动作** —— 动作脚本（AC）读取参数、计算和选择，再调用移动、采集等已有工具。同一角色的冲突动作由一处裁决。
4. <a id="result"></a>**看真实结果** —— 检查实际产出和后态，学习者据此保留、改进或撤回方法。

> <a id="boundary"></a>**③ 验收边界** —— 工具返回成功 **≠** 游戏目标完成。同一份数据的三套口径不可相加；读不到的格子一律写「未接入」，不用历史冒充现状。

## 游戏里长什么样

<p align="center">
  <img src="assets/ui-panel.svg" alt="游戏内 RDD 统一面板：页签、四个编号段、切角按钮与底部状态网格" width="100%">
</p>

游戏内是**一个统一的窗口**：加载哪个模块就多一页，点页签切页，游戏不暂停。

**图上标号** ① [页签即入口](#p1) · ② [段位有语义](#p2) · ③ [切角就是按钮](#p3) · ④ [段头三件套](#p4) · ⑤ [底部就是状态](#p5)

- <a id="p1"></a>**① 页签即入口** —— 加载哪个模块就多一页。点页签切页，游戏不暂停。
- <a id="p2"></a>**② 段位有语义** —— `01`–`04` 不是装饰编号，对应操作顺序：模式 → 镜头 → 跟随 → 收尾。
- <a id="p3"></a>**③ 切角就是按钮** —— 右下切角是可点的形状语言，平面块用于显示。
- <a id="p4"></a>**④ 段头三件套** —— 编号块 + 粗体中文 + 拉宽英文小标，构成一套稳定的段头语法。
- <a id="p5"></a>**⑤ 底部就是状态** —— 相机 / 机位 / 附身 / 夜视 四项常驻，一眼看出当前态，不用进子菜单。

界面用的是同一套视觉语法 —— 单一强调色、切角即按钮、编号块、拉宽英文小字、1px 细线分区、短硬动效。**不是装饰，是可读性约定**：整屏只允许一个强调色；中文承担语义，粗体优先给中文；分区用 1px 细线，不用色块和阴影。

<p align="center">
  <img src="assets/ui-language.svg" alt="界面设计语言六条法则与组件大样" width="100%">
</p>

<p align="center">
  <img src="assets/images/ai-in-world.png" alt="实机截图：AI 同伴以真实游戏实体存在（名字牌 RDD）" width="100%">
</p>

> 上图为实机截图：AI 同伴以真实游戏实体存在，不是录像或 P 图。全部实机图与各自证明的结论见本页末尾的[实机截图一览](#shots)。

## 监测台：把每一条事件摊开

<p align="center">
  <img src="assets/monitor-map.svg" alt="监测台九个分区：AI 上下文、任务链、世界与资产、环境与基建、AC 动作脚本、学习与经验、工具与观测、实验统计、运行与文档" width="100%">
</p>

监测台是**只读投影** —— 它不控制游戏，只把已经发生的每一条事件摊开看：**AI 实际收到了什么**（规划 / 执行 / 复盘三路上下文分开摆，不混）、**任务链走到哪**（主线三层树 + 支线日常 + 断点缺口）、**经验学到没学到**（经验库原文 + 经验链数据流 + 携带器判定）、**工具面通没通**（目录、调用证据、埋点）。

游戏没跑也能看，但看到的是**历史**，不是现在。

<p align="center">
  <img src="assets/images/monitor.png" alt="实机截图：监测台的任务链页，能看到 AI 实际收到的上下文与工具调用" width="100%">
</p>

<p align="center">
  <img src="assets/images/monitor-tokens.png" alt="实机截图：监测台的 Token 消耗速率页，逐轮差分出 token/分钟与每小时走势" width="100%">
</p>

> 两张均为实机截图：上为任务链本体页，下为 Token 消耗速率页（口径：三套口径不可相加，图中空白不等于 0）。

## 证据台账

<p align="center">
  <img src="assets/ledger-board.svg" alt="证据台账：10 小时连续无人值守、3 次随机重开到达地狱、1296 条公开事件样本、61 秒实机录屏，以及统一验证口径" width="100%">
</p>

数字是**项目记录口径**，原证未公开，不冒充可复算：10 小时连续完全无人值守稳定生存（单次记录，不是中位数）；3 次随机重开都到达地狱；1296 条公开事件样本 + 61 秒实机录屏，随仓库附在 [data-samples/](data-samples/README.md)（附校验和）。

统一口径（2026-12-05）：框架类型与架构已在代码层完整实现过；端到端闭环约 **1/4** 已验证，3/4 的模块与场景仍未验。

> **两个百分比不是一回事**：**1/4** 是「端到端闭环已验证的场景占比」，分母是场景；**约 50%** 是「完整 harness 下代码的实机验证覆盖率」（项目口径），分母是代码模块、且指重构后的目标状态，不是当前实测。两者分母不同，不能互相印证，也不能拿 50% 说端到端验了 50%。

## 当前阶段（2026-12）

为适配新宿主版本（MC 1.21.1 / NeoForge / 内部新宿主线，公开版本号仍标 0.1.3-dev），正在把游戏内实现重新迁回项目仓库；回退前的完整实现分支与实机证据保留在内部，公开层继续是脱敏投影。按资源约束管理范围：**harness 与验证链路优先，游戏内 runtime 放缓**。

**为什么要重构、更新版本：**

- **新版本的执行层更强大了**，旧版本已经跟不上它的能力；
- 我们走的是**模块化产品路线**：按能力与需求拆模块，harness 里给每个模块留**分区开关**，用来适配不同能力的模型和不同需求，不是一套代码硬扛所有场景；
- 旧版本部分模块**耦合**，**这是我的验证失误**：耦合让 AI 难管理，回归补丁越叠越乱；重构成模块，是为了让 AI 能接手、把混乱的回归补丁清掉；
- 在完整 harness 下，**代码的实机验证覆盖率可达到约 50%（项目口径，指重构后的目标状态）**，用真实的游戏后态验证代替早期「拍脑袋补丁」，避免把早期病根带进新线；
- 所以这是「按新版本重贴 + 模块化重构」，**不是推倒重来**：设计、验证方法和行为数据都还在。

想看代码在哪、怎么构建、怎么判断能不能信 → 走 [开发者通道](DEVELOPER.md)。

## 仓库分工

<p align="center">
  <img src="assets/repo-topology.svg" alt="四仓分工图：rdd-harness 是本体，minecraft-numen 是代码投影证明，rdd-docs-public 是记录与展示，本仓是导航与状态" width="100%">
</p>

**图上标号** ① [四个仓怎么读](#repos) · ② [私有主库不在公开范围](#private)

- <a id="repos"></a>**① 四个仓** —— [rdd-harness](https://github.com/nuomi2422/rdd-harness)（本体：指令与工具）、[minecraft-numen](https://github.com/nuomi2422/minecraft-numen/tree/main)（代码投影证明）、[rdd-docs-public](https://github.com/nuomi2422/rdd-docs-public/tree/main)（记录与展示）、本仓（导航与状态）。角色说明见 [DEVELOPER.md](DEVELOPER.md) 与 [SOURCE-MAP.md](SOURCE-MAP.md)。
- <a id="private"></a>**② 私有主库** —— rdd-docs 含原证与全部原始日志，不在公开范围。公开层是脱敏后的稳定线，不承诺可复算。

## 实机截图一览

<a id="shots"></a>

| 图 | 证明 |
|---|---|
| ![AI 在游戏里](assets/images/ai-in-world.png) | AI 同伴以真实游戏实体存在（名字牌 RDD），不是录像或 P 图 |
| ![AI 的决策聊天](assets/images/ai-chat-gear.png) | AI 会按「拿装备→回箱存储→补食物」做多步决策，而不是单步工具调用 |
| ![AI 的恢复聊天](assets/images/ai-chat-recovery.png) | 死亡后能自己说明处境（空手、掉落点、路上风险）并重排计划 |
| ![监测台](assets/images/monitor.png) | 有独立观测面，能看到 AI 实际收到的上下文与工具调用（不是靠模型自述） |
| ![相机面板](assets/images/ui-camera-panel.png) | 游戏内 UI 不是纯命令行，有可点的相机面板（选 AI 附身/机位/录制）—— 该图为**界面改造前**的旧版样式 |
| ![Token 消耗速率](assets/images/monitor-tokens.png) | 逐轮差分出 token/分钟与每小时走势（口径：三套口径不可相加，图中空白不等于 0） |

## 其他入口

- [DEVELOPER.md](DEVELOPER.md)：**开发者通道** —— 代码在哪、怎么构建、判据与上手顺序。
- [AI-ENTRY.md](AI-ENTRY.md)：**AI 通道** —— 给 AI 的阅读顺序与 5 分钟路线。
- [REVIEWER.md](REVIEWER.md)：给审核员的 5 分钟五问导读。
- [EXPERIMENTS.md](EXPERIMENTS.md)：长程实跑的可引事实与缺口。
- [STATUS.md](STATUS.md)：能据公开材料说到哪里。
- [GLOSSARY.md](GLOSSARY.md)：十个词看懂项目。
- [QUICKSTART.md](QUICKSTART.md)：第一次来怎么读。
- [docs/visuals.md](docs/visuals.md)：**图集** —— 数据路线、界面设计语言、游戏内面板、监测台结构、仓库拓扑、证据台账与全部实机截图。
- [tools/figures/](tools/figures/README.md)：本页这些图**不是手画的**，是脚本生成的 —— 源、用法与一致性校验都在这里。
- [data-samples/](data-samples/README.md)：一次完整运行的时间线、监测台/相机抽样与实机录屏，附校验和。
- 源码：[minecraft-numen](https://github.com/nuomi2422/minecraft-numen/tree/main)（本仓旧源码已归档，不是当前实现）。
- 授权与许可见各仓 LICENSE / CONTRIBUTING / DCO。
