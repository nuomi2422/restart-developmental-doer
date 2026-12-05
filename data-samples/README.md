# 公开数据样本

这里放的是**真实运行导出的样本**，用于降低核验成本：一次 38 分钟的实机运行（1296 条事件）＋监测台与相机的抽样。

## 文件

| 文件 | 内容 |
|---|---|
| `timeline.jsonl` | 完整时间线：每条事件的时间、类型、摘要与回查指针（`ts/tsIso/kind/summary/ref`） |
| `path.jsonl` | 从 tool_result 解析的移动点（`ts,x,y,z`），用于还原路径 |
| `index.json` | 本次运行的计数与首尾时间（与 timeline 对得上） |
| `query.mjs` | 切片/前后文查询脚本（`node query.mjs --kind ...`） |
| `ai-sample.jsonl` | 监测台 ai.jsonl 前 30 条（AI 事件流） |
| `tools-sample.jsonl` | 监测台 tools.jsonl 前 30 条（工具调用） |
| `camera-sample.jsonl` | 相机时间线最近 20 条（kind/phase/text/media 摘要） |
| `video/self-rescue-60s.mp4` | 61 秒实机录屏（从 116 秒原始录制截取，未改画面） |
| `manifest.json` | 每个文件的字节数与 **SHA-256 校验和** |

## 自己核一遍（不需要连游戏）

```bash
node -e "const fs=require('fs');const a=fs.readFileSync('timeline.jsonl','utf8').trim().split('\n').map(JSON.parse);const c={};for(const e of a)c[e.kind]=(c[e.kind]||0)+1;console.log(c,'total='+a.length)"
```

期望与 `index.json` 的 `counts` 一致，`total=1296`。

## 脱敏与边界

- 本机绝对路径一律替换为 `<local>`；不包含账号、令牌或私人聊天。
- 这是**一次运行的完整样本**，不是全部数据（私有主库保留上百小时日志）；录屏可在审核期间按需提供。
- 样本可核对结构、计数、时间线连续性；不承诺能据此复算全部结论。
