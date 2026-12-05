# RDD · Restart Developmental Doer

**本体是一个「AI 自主管理大型项目」的工程 harness；Minecraft 是它的压力测试场。**

## 两个入口（按你的身份选一个）

### 人类通道 → [HUMAN.md](HUMAN.md)

> 建议：如果有 AI 助手，让它先走 AI 通道读完，再回来自己看 HUMAN.md；不想用也没关系，这一页就够了。

HUMAN.md 只放你真正需要看的东西：一段总介绍、项目决策方向、DSH 默认 AGENTS.md（脱敏）和几张实机图片。

### AI 通道 → [AI-ENTRY.md](AI-ENTRY.md)

给 AI 读者：架构 MCP + AGENTS.md 指针驱动，说明四个仓各自是什么、验证数据在哪、指令与工具怎么用、代码现在到哪一步。**5 分钟路线在文末。**

## 这是什么（三句话）

1. **本体**：让多个 AI 在单人架构师的指令、门禁与记录下，管理一个真实的大型代码项目（就是这个源码仓）。
2. **试验场**：Minecraft——随机、惩罚重、可观测、可回放，用来检验长程自主执行靠不靠谱。
3. **副产物**：游戏内的生存与建造只是证据来源；方法论（验证分级、证据边界、记录纪律）才是要交付的东西。

## 五个问题（30 秒）

| 问题 | 回答 |
|---|---|
| 这是什么 | AI 自主管理项目的工程 harness；Minecraft 是压力测试场 |
| 凭什么信 | 验证六级证据 + 可查记录 + 公开架构 MCP；长程实跑见 [实验摘要](EXPERIMENTS.md) |
| 到哪了 | 外置 harness 已跑；游戏内单步/多步任务链已跑通；端到端闭环约 1/4 已验证，3/4 的模块与场景仍未验 |
| 卡在哪 | 长线 AI 缺代价/身体/时间感；外置 harness 的指令与工具会腐烂；时间与费用不足 |
| 要什么 | 模型额度、Agent 可靠性方向的反馈、少量算力与存储；判据见 [REVIEWER.md](REVIEWER.md) |

## 当前阶段（2026-12）

为适配新宿主版本（MC 1.21.1 / NeoForge / 内部新宿主线（公开版本号仍标 0.1.3-dev，内部称 0.1.5 线）），正在把游戏内实现重新迁回项目仓库；回退前的完整实现分支与实机证据保留在内部，公开层继续是脱敏投影。按资源约束管理范围：**harness 与验证链路优先，游戏内 runtime 放缓**。

## 其他

- [REVIEWER.md](REVIEWER.md)：给审核员的 5 分钟五问导读。
- [EXPERIMENTS.md](EXPERIMENTS.md)：长程实跑的可引事实与缺口。
- [STATUS.md](STATUS.md)：能据公开材料说到哪里。
- [GLOSSARY.md](GLOSSARY.md)：十个词看懂项目。
- 源码：[minecraft-numen](https://github.com/nuomi2422/minecraft-numen/tree/main)（本仓旧源码已归档，不是当前实现）。
- 授权与许可见各仓 LICENSE / CONTRIBUTING / DCO。
