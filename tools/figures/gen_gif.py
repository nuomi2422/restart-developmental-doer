#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 loop.gif —— 终末地风格的六段闭环流动动画。

逐帧生成 SVG → Chrome 渲染 PNG → ffmpeg 合成 GIF。
"""
import io, os, subprocess, sys, shutil, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen as G

# 仓库根 = 本文件上两级（tools/figures/gen_gif.py -> 仓库根）
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ASSET = os.path.join(ROOT, "assets")
# 中间帧不入库，落在系统临时目录
OUT_DIR = os.path.join(tempfile.gettempdir(), "rdd-fig-frames")

# Chrome / ffmpeg 可用环境变量覆盖，找不到就报错说明，不静默产出坏文件
CHROME = os.environ.get("RDD_CHROME") or shutil.which("chrome") or shutil.which("google-chrome") \
    or shutil.which("chromium") or r"C:/Program Files/Google/Chrome/Application/chrome.exe"
FFMPEG = os.environ.get("RDD_FFMPEG") or shutil.which("ffmpeg")

W, H = 960, 420
N = 24          # 帧数
STEPS = [
    ("01", "世界观测", "WATCH", "取得世界状态"),
    ("02", "有界计算与存储", "COMPUTE", "规划与参数"),
    ("03", "读取与检索", "RETRIEVE", "记忆与经验"),
    ("04", "任务与动作", "ACT", "组合动作"),
    ("05", "世界结果", "REALITY", "看真实产出"),
    ("06", "学习反馈", "LEARN", "保留或撤回"),
]


def frame_svg(i):
    """第 i 帧：当前步高亮（酸黄边框 + 提亮），其余压暗。"""
    cur = (i // (N // len(STEPS))) % len(STEPS)
    s = G.head(W, H, "RDD 数据闭环", "世界观测 → 计算存储 → 读取检索 → 任务动作 → 世界结果 → 学习反馈")
    s += G.grid(W, H)
    s += G.topbar(W, "RDD · THE LOOP", "// DATA ROUTE")

    bw, bh = 276, 92
    xs = [36, 342, 648]
    rows = [116, 244]

    def box(x, y, k, active):
        num, zh, en_t, d = STEPS[k]
        fill = G.PANEL2 if active else G.PANEL
        stroke = G.SIGNAL if active else G.RULE
        sw = 2 if active else 1
        o = G.cut_rect(x, y, bw, bh, 12, fill, stroke, sw)
        o += G.txt(x + 20, y + 32, num, fs=15, weight="700",
                   fill=G.SIGNAL if active else G.INK2)
        o += G.txt(x + 52, y + 32, zh, fs=15, weight="700",
                   fill=G.INK if active else G.INK2)
        o += G.en(x + 52, y + 52, en_t, fs=10, fill=G.INK2 if active else G.RULE)
        o += G.txt(x + 20, y + 74, d, fs=12, fill=G.INK2 if active else G.RULE)
        if active:
            o += f'<rect x="{x}" y="{y}" width="3" height="{bh}" fill="{G.SIGNAL}"/>'
        return o

    for k in range(6):
        col, row = k % 3, k // 3
        x, y = xs[col], rows[row]
        s += box(x, y, k, k == cur)

    # 箭头
    s += G.arr(xs[0] + bw + 6, rows[0] + bh / 2, xs[0] + bw + 22, rows[0] + bh / 2)
    s += G.arr(xs[1] + bw + 6, rows[0] + bh / 2, xs[1] + bw + 22, rows[0] + bh / 2)
    s += G.arr(xs[2] + bw / 2, rows[0] + bh, xs[2] + bw / 2, rows[1] - 10)
    s += G.arr(xs[2] - 10, rows[1] + bh / 2, xs[2] - 26, rows[1] + bh / 2)
    s += G.arr(xs[1] - 10, rows[1] + bh / 2, xs[1] - 26, rows[1] + bh / 2)

    # 回环：走外圈，不穿过任何盒子
    yback = rows[1] + bh + 18
    s += (f'<path d="M{xs[0]+bw/2} {rows[1]+bh} V{yback} H16 V{rows[0]+bh/2+34} H{xs[0]-8}" '
          f'stroke="{G.SIGNAL}" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>')

    # 进度条 + 阶段文字
    px0, pw = 36, W - 72
    s += G.rule(px0, 372, pw, G.RULE)
    step = pw / len(STEPS)
    s += f'<rect x="{px0 + step*cur}" y="371" width="{step}" height="3" fill="{G.SIGNAL}"/>'
    s += G.txt(px0, 396, "当前：", fs=12, fill=G.INK2)
    s += G.txt(px0 + 40, 396, f"{STEPS[cur][0]} {STEPS[cur][1]}", fs=13,
               weight="700", fill=G.SIGNAL)
    s += G.txt(W - 36, 396, f"{i+1}/{N}", fs=12, fill=G.INK2, anchor="end")

    s += G.ARROW_DEFS + '</svg>'
    return s


def main():
    for tool, name in ((CHROME, "Chrome"), (FFMPEG, "ffmpeg")):
        if not tool or not os.path.exists(tool):
            sys.exit(f"找不到 {name}。请安装后设置 RDD_FFMPEG / RDD_CHROME 环境变量。")
    if os.path.isdir(OUT_DIR):
        shutil.rmtree(OUT_DIR)
    os.makedirs(OUT_DIR)
    for i in range(N):
        p = os.path.join(OUT_DIR, f"f{i:02d}.svg")
        with io.open(p, "w", encoding="utf-8") as f:
            f.write(frame_svg(i))
        png = os.path.join(OUT_DIR, f"f{i:02d}.png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", f"--screenshot={png}",
                        f"--window-size={W},{H}", "file:///" + p.replace("\\", "/")],
                       capture_output=True)
        print("frame", i, "ok")

    out = os.path.join(ASSET, "loop.gif")
    subprocess.run([FFMPEG, "-y", "-framerate", "6", "-i", os.path.join(OUT_DIR, "f%02d.png"),
                    "-vf", "scale=960:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4",
                    "-loop", "0", out], capture_output=True)
    print("gif:", out, os.path.getsize(out) if os.path.exists(out) else "MISSING")


if __name__ == "__main__":
    main()
