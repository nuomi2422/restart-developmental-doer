# RDD · Restart Developmental Doer

**我用 Minecraft 当压力测试场，研究「AI 自主管理大型项目」的工程方法。**

> 本体不是游戏，是 **harness 工程流**：让多个 AI 在单人架构师的指令、门禁与记录下，管理一个真实的大型代码项目。Minecraft 是第二层——一个随机、惩罚重、可观测、可回放的试验场，用来检验长程自主执行靠不靠谱。

项目 fork 自 [Dwinovo 的 Numen](https://github.com/Dwinovo/minecraft-numen)：原作者提供游戏内 AI 同伴底座，我在其上做长程任务、世界状态、动作组合（AC）、学习和工程验证。**目前是开发与组合验证阶段，不是完成的玩家发行版。**

## 五个问题（30 秒）

| 问题 | 回答 |
|---|---|
| 这是什么 | 一个「AI 自主管理项目」的工程 harness；Minecraft 是压力测试场 |
| 凭什么信 | 验证六级证据（源码→测试→构建→安装→调用→世界后态）+ 可查记录 + 公开架构 MCP；长程实跑有项目记录（见[实验摘要](EXPERIMENTS.md)） |
| 到哪了 | 外置 harness：宏观架构理解、验证可查、多模型协作初级稳定；游戏内：单步/多步任务链已跑通，完整闭环约 1/4 未验 |
| 卡在哪 | 长线 AI 的意图与人类不一致（缺代价/身体/时间感）；外置 harness 的指令与工具会腐烂；时间与费用不足 |
| 要什么 | 模型额度与上下文预算、Agent 可靠性方向的反馈、少量算力与存储；判据见 [REVIEWER.md](REVIEWER.md) |

## 分工（避免误读「自主」）

- **人（我）= 架构师 + 授权者 + 最终验收**：定方向、给边界、看证据。
- **AI = 执行层**：拆批、写码、验证、集成、记录；靠 AGENTS.md 指针与目标交接，不靠一个超长会话硬扛。
「自主」指的是执行层自主，不是「人什么都不管」。

## 项目结构：四个公开入口 + 一个私有主库

```mermaid
flowchart LR
    H["rdd-harness<br/>本体：工程流 / 工具 / 门禁"]
    S["minecraft-numen<br/>源码：游戏内 runtime（试验场）"]
    F["restart-developmental-doer<br/>门面：导航 / 状态 / 术语"]
    D["rdd-docs-public<br/>公开架构知识层 · 图谱 / MCP"]
    H --> S
    F --> H
    F --> D
    D -. 架构依据 .-> S
```

`rdd-harness` 是**本体**；源码仓是它管理的真实项目，也是第二层实验；`rdd-docs-public` 是脱敏后的架构知识层；门面只负责导航与状态，不复制正文。

## 第一次来，从这三页开始

> 只有 5 分钟：直接看 **[REVIEWER.md](REVIEWER.md)**（是什么/分工/证据/哪些没做）。

- **[实验摘要](EXPERIMENTS.md)**：长程实跑的可引事实与字段（含哪些还没公开原证）。
- **[当前状态](STATUS.md)**：已有、未验、下一步，以及历史记录为什么不能当今天的结论。
- **[十个词看懂项目](GLOSSARY.md)**：AC、宿主、身体、轮回等词各一句话。

> **找游戏源码，请去 [minecraft-numen 的 main 分支](https://github.com/nuomi2422/minecraft-numen/tree/main)。本仓旧源码、补丁、工具和文档已移入 [archive/](archive/README.md)，不是当前实现或安装教程。**

## AI 专用通道

- **[AI-ENTRY.md](AI-ENTRY.md)**：外部编码、架构与验证 AI 的统一入口；先查架构 MCP，再读源码、Harness、门面三个实现仓与 `rdd-docs-public` 独立知识层。
- 我是 **Harness 工程师与架构师**（高中生，独立开发）；架构和 Harness 是强项；游戏源码有大量实机运行内容，不是空项目，但完整框架尚未整体验收。
- [AGENTS.md](AGENTS.md) 只放机器可执行指针，不复制第二份当前状态。

## 查架构：先逛图谱，再读正文

- **[公开架构图谱与 MCP](https://github.com/nuomi2422/rdd-docs-public/tree/main/图谱)**：按目标、模块、关系、决策和来源展开；可用 `arch_overview`、`arch_search`、`arch_focus`、`arch_status`。
- **[公开架构正文](https://github.com/nuomi2422/rdd-docs-public/tree/main/架构)**：图谱指向的设计与证据位置。
- 图谱是索引，不是世界真值、部署证明或开工授权；实现状态回源码和真实回执核。

## 项目怎样工作

1. **看世界**：取得自己、附近环境及已知基地资源的可靠状态，区分当前、过期和未知。
2. **选任务和方法**：规划长期目标；执行者根据现场选择主线、支线或日常任务，并能说明为什么。
3. **组合动作**：动作脚本（AC）读取参数、计算和选择，再调用移动、采集等已有工具。多项检查可同时进行，但同一角色的冲突动作由一处裁决。
4. **看真实结果**：检查实际产出和后态，学习者据此保留、改进或撤回方法。工具返回成功不等于游戏目标完成。

这些是完整框架的设计与正在接线的能力，**不是全部已交付的功能列表**。当前以“安家过夜”等场景检验接线，不以过一夜代替完整通关或所有能力验收。

## 你要找的东西在哪

| 想看什么 | 仓库 | 阅读分支 |
|---|---|---|
| 工程流本体、工具与门禁 | [rdd-harness](https://github.com/nuomi2422/rdd-harness/tree/main) | main |
| 游戏代码和模块目录 | [minecraft-numen](https://github.com/nuomi2422/minecraft-numen/tree/main) | main |
| 当前公开设计与准备范围 | [rdd-docs-public](https://github.com/nuomi2422/rdd-docs-public/tree/main) | main |
| 项目全貌、术语、状态与入门 | **本仓** restart-developmental-doer | master |

另有私有维护主库 rdd-docs/master，保留内部原件与历史，**不是公开读者的必经入口**。公开文档是逐篇审查后的摘要，不是完整知识库或所有实验原件的镜像。[源码地图](SOURCE-MAP.md)提供各仓身份说明。

## 玩家与开发者分别怎么看

**玩家：** 先读[快速开始的玩家边界](QUICKSTART.md#玩家想直接体验)；不要从本仓归档复制旧插件或按旧补丁重装。原版 Numen 的体验与完整 RDD 框架是两件事，不把原版运行成功写成 RDD 已验收。

**开发者：** 在源码仓 main 看领域逻辑、游戏适配与底座目录；在公开文档看设计，在 Harness 看工程工具。具体环境和构建限制见[快速开始](QUICKSTART.md#开发者想看实现)。欢迎指出可复现的问题、补适配和验证；本页不承诺全模组已适配。

## 当前阶段（2026-12）

为适配新宿主版本（MC 1.21.1 / NeoForge / Numen 0.1.5），正在把游戏内实现重新迁回项目仓库；旧线冷冻保留，公开层继续是脱敏投影。这是“重贴代码”的阶段，不是推倒重来。按资源约束管理范围：**harness 与验证链路优先，游戏内 runtime 放缓**。

## 来源、许可与费用

保留 Numen 及其他第三方署名和各自许可；本仓说明不覆盖上游代码、API、名称或美术资源授权。本仓既有材料按 [LICENSE](LICENSE) 及适用声明保留，新贡献见 [CONTRIBUTING](CONTRIBUTING.md) 与 [DCO](DCO)。项目自有开源代码不收软件许可费，不承诺无限免费模型调用、计算资源或第三方服务。Harness 的前瞻许可范围见其[许可说明](https://github.com/nuomi2422/rdd-harness/blob/main/LICENSING.md)，不是对旧 MIT 核心已完成重许可的声明。

## 历史资料

[archive/](archive/README.md)仅用于追溯旧实现和当时的实验，旧数字、旧路径和旧流程不代表现在。新读者不需要先读完归档。文档日期、状态依据和未公开原证的限制统一见 [STATUS.md](STATUS.md)。
