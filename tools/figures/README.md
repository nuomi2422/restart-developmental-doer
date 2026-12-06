# 图件生成器

本目录是门面仓**图件的源**。`assets/` 下的 SVG 与 GIF 由这里的脚本生成，不是手工画的；
改图请改脚本后重新生成，不要直接改 `assets/` 里的文件（否则下次生成会被覆盖）。

## 目录内容

| 文件 | 作用 | 产出 |
|---|---|---|
| `gen.py` | 主图生成器（9 张图 + hero banner） | `assets/*.svg` |
| `gen_strip.py` | 细条 banner 生成器 | `assets/banner-strip.svg` |
| `gen_gif.py` | 六段闭环动画（逐帧 SVG → PNG → GIF） | `assets/loop.gif` |
| `preview.py` | 把 README 渲染成本地 HTML，用于本地查排版 | 临时目录里的 `rdd-readme-preview.html` |

**不在生成范围**：`assets/images/` 下的 PNG 是实机截图（游戏内面板、监测台页面），由实机抓取得到，没有脚本源。

## 环境要求

- **Python 3.8+**，只用标准库（`io`/`os`/`re`/`html`/`subprocess`/`shutil`/`tempfile`），无第三方依赖。
- 仅 `gen_gif.py` 需要外部程序：**Chrome**（渲染逐帧 SVG）和 **ffmpeg**（合成 GIF）。
  两者都可用环境变量指定，找不到时脚本会直接报错退出，不会静默产出坏文件。

## 用法

```bash
cd tools/figures

python3 gen.py            # 生成 9 张主图 + banner.svg
python3 gen_strip.py      # 生成 banner-strip.svg
python3 preview.py        # 本地预览 README（输出路径会打印在终端）

# gen_gif.py 需要 Chrome 与 ffmpeg
export RDD_FFMPEG=/path/to/ffmpeg      # 可选，脚本也会自动在 PATH 里找
export RDD_CHROME=/path/to/chrome      # 可选，同上
python3 gen_gif.py
```

脚本一律按**自身位置推导仓库根**，所以在任意目录调用都写到同一个 `assets/`，不存在写错位置的问题。
`gen_gif.py` 的中间帧落在系统临时目录，不入库。

## 设计约定（改图前先读）

**终末地风格**——视觉语言与游戏内 UI 实现一一对应，改图时不要破坏这套对应关系：

| 图件元素 | 脚本函数 | 游戏内对应 |
|---|---|---|
| 切角矩形 | `cut_rect()` / `cut_rect_lb()` | `CutCorners.cutBottomLeft` |
| 编号块 | `num_block()` | 编号徽标 |
| 拉宽英文 | `en()`（字距 `.18em`） | 英文小标 |
| 1px 分区线 | `rule()` | 面板分隔线 |
| 圆形指针 | `pin()` | 图内跳转指针 |

**配色**是常量区（`BG`/`PANEL`/`SIGNAL` 等），唯一强调色 `#FFFA00`，深底 `#161616`。
改配色改常量，不要在单个图里写死颜色。

**编号块不带数字**——数字只留给 `pin()` 跳转指针，避免两个编号体系混读。

## 两条硬规则

1. **图里放不了可点击链接。** GitHub 用 `<img>` 渲染 SVG，内部 `<a>` 会被过滤掉。
   所以指针一律用「编号」表达（`pin()` 画圆号），由 README 正文给出**同号**的跳转链接。
   改图时若增删指针编号，README 正文里的对应链接也要同步改，否则编号对不上。

2. **裸 `&` 会让整个 SVG 解析失败。** 所有文本必须走 `esc()` 转义后再进 XML。

## 改完怎么验

```bash
# 1. 重新生成后应无 diff（有 diff 说明改动是预期的）
git -C ../.. diff --stat assets/

# 2. 本地预览 README 排版与图片加载
python3 preview.py

# 3. 门面入口自检（内链、锚点、本机路径泄露）
node ../../tools/check-entry.cjs
```

真正的验收标准是**远端 GitHub 渲染**：README 的图、编号指针、蓝链都要正常。
本地预览器只覆盖本仓 README 用到的语法，与 GitHub 渲染不是一回事。
