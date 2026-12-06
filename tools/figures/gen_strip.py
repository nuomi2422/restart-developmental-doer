# -*- coding: utf-8 -*-
"""评审友好版门面：细条 banner + 图集页。

背景（2026-12-05 评审反馈）：
原门面首屏被 360px 高的 hero banner 占住，评审先看到美术而不是"这是什么"。
本脚本产出：
  - banner-strip.svg  200px 细条：项目名 + 一句话定位 + 真实数字，作为窄条贴顶
  - 其余视觉资产保留在仓库，但主 README 不再首屏铺开（图集见 docs/visuals.md）
"""
import io, os

# 仓库根 = 本文件上两级（tools/figures/gen_strip.py -> 仓库根）
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets")

BG      = "#161616"
STAGE   = "#1E1E1E"
PANEL   = "#191919"
PANEL2  = "#222222"
CHIP    = "#2E2E2E"
TAG     = "#3A3A3A"
INK     = "#EDEDED"
INK2    = "#A3A3A3"
RULE    = "#353535"
SIGNAL  = "#FFFA00"
ON      = "#161616"

STYLE = """
  .ui{font-family:"Saira","Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif}
  .num{font-variant-numeric:tabular-nums}
"""


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def txt(x, y, s, fs=13, fill=INK, weight="400", anchor="start"):
    return (f'<text x="{x}" y="{y}" class="ui" font-size="{fs}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>')


def en(x, y, s, fs=11, fill=INK2, weight="400", anchor="start", track=0.18):
    return (f'<text x="{x}" y="{y}" class="ui" font-size="{fs}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{track}em">{esc(s)}</text>')


def rule(x, y, w, color=RULE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="1" fill="{color}"/>'


def write(name, svg):
    path = os.path.join(OUT, name)
    # newline="\n"：不把 \n 转成 \r\n，保证跨平台字节一致（见 gen.py 同处注释）
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", path, len(svg), "bytes")


def gen_strip():
    """200px 细条 banner —— 只承担「项目名 + 一句话定位 + 真实数字」，不承担美术叙事。

    高度压到 200px：评审第一屏先看到文字与定位，而不是一张大图。
    数字取自已有文档口径（REVIEWER / EXPERIMENTS / 图谱 README），未新增未核实数字。
    """
    W, H = 1280, 200
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="RDD · Restart Developmental Doer — AI 自主管理大型项目的工程 harness，Minecraft 是压力测试场">\n'
         f'<title>RDD · Restart Developmental Doer</title>\n'
         f'<style>{STYLE}</style>\n'
         f'<rect width="{W}" height="{H}" fill="{BG}"/>\n')

    # 左侧：项目名 + 一句话定位
    s += f'<rect x="40" y="38" width="14" height="14" fill="{SIGNAL}"/>'
    s += en(64, 49, "RDD · RESTART DEVELOPMENTAL DOER", fs=12, fill=INK, weight="700")
    s += txt(40, 106, "本体：AI 自主管理大型项目的工程 harness",
             fs=27, weight="700")
    s += txt(40, 140, "Minecraft 是它的压力测试场。人 = 架构师 + 授权者 + 验收；AI = 执行层。",
             fs=15, fill=INK2)
    s += txt(40, 166, "「自主」指执行层自主，不是「人不管」。",
             fs=14, fill=INK2)

    # 右侧：真实数字条（3 项，避免 4 项挤在一起互相压字）
    nums = [("10 小时", "连续无人值守"), ("3 次", "随机重开到地狱"),
            ("1/4", "端到端已验证")]
    bx = 906
    for n, lab in nums:
        s += f'<rect x="{bx}" y="44" width="2" height="46" fill="{SIGNAL}"/>'
        s += txt(bx + 14, 72, n, fs=25, weight="700", fill=SIGNAL)
        s += txt(bx + 14, 94, lab, fs=12, fill=INK2)
        bx += 122

    # 底部 1px 分区线
    s += rule(0, H - 1, W)
    s += '</svg>'
    write("banner-strip.svg", s)


if __name__ == "__main__":
    gen_strip()
