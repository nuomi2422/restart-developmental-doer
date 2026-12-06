#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RDD 门面图生成器 —— 终末地风格（深底 + 酸黄强调 + 切角 + 编号块 + 拉宽英文 + 1px 细线）。

组件与游戏内实现一一对应：
  CutCorners  -> cut_rect()
  编号块      -> num_block()
  拉宽英文    -> en()          (字距 .18em)
  1px 分区线  -> rule()
  图内指针    -> pin()          (圆形编号，供 README 正文的可点击链接配对)

★ 图里放不了可点击链接（GitHub 以 <img> 渲染 SVG，链接失效），
  所以指针一律用「编号」表达，README 正文里给出同号的跳转链接。
"""

import io, os, sys

# 仓库根 = 本文件上两级（tools/figures/gen.py -> 仓库根）
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets")

# ---------------------------------------------------------------- 调色板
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
DANGER  = "#FF8A7A"

STYLE = """
  .ui{font-family:"Saira","Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif}
  .num{font-variant-numeric:tabular-nums}
"""


def esc(s):
    """XML 文本转义 —— 裸 & 会让整个 SVG 解析失败（踩过）。"""
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def head(w, h, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
            f'<title>{esc(title)}</title>\n<desc>{esc(desc)}</desc>\n'
            f'<style>{STYLE}</style>\n<rect width="{w}" height="{h}" fill="{BG}"/>\n')

def write(name, svg):
    path = os.path.join(OUT, name)
    # newline=""：不把 \n 转成 \r\n。Windows 上默认会把 LF 转 CRLF，
    # 导致生成物与仓库里的字节不一致（--check 会误报 MISMATCH）。
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", path, len(svg), "bytes")


# ---------------------------------------------------------------- 校验模式
def check_all():
    """重新生成到临时目录，与仓库 assets 逐字节比对。

    用途：证明「assets 里的图确实是本脚本生成的」，防止手改图或改脚本忘跑。
    有差异即退出码 1。
    """
    import tempfile, hashlib, shutil
    tmp = tempfile.mkdtemp(prefix="rdd-fig-check-")
    global OUT
    real_out = OUT
    try:
        OUT = tmp
        for fn in (gen_banner, gen_two_layers, gen_verify, gen_pipeline,
                   gen_ui_language, gen_panel, gen_monitor, gen_repo, gen_ledger,
                   gen_entry_map, gen_entry_arrows):
            fn()
        OUT = real_out
        bad = []
        for name in sorted(os.listdir(tmp)):
            a = os.path.join(tmp, name)
            b = os.path.join(real_out, name)
            if not os.path.exists(b):
                bad.append((name, "仓库里没有这张图"))
                continue
            ha = hashlib.md5(open(a, "rb").read()).hexdigest()
            hb = hashlib.md5(open(b, "rb").read()).hexdigest()
            if ha != hb:
                bad.append((name, "内容与生成器不一致（多半是手改了图，或改了脚本没重跑）"))
        if bad:
            for name, why in bad:
                print("MISMATCH", name, "-", why)
            sys.exit(1)
        print("OK  %d 张图与生成器完全一致" % len(os.listdir(tmp)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- 组件
def cut_rect(x, y, w, h, corner=10, fill=CHIP, stroke=None, sw=1):
    """右下切角矩形 —— 与游戏内 CutCorners.cutBottomLeft 同构。"""
    p = f'M{x} {y} H{x+w} V{y+h-corner} L{x+w-corner} {y+h} H{x} Z'
    s = f' fill="{fill}"' if fill else ' fill="none"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw}"'
    return f'<path d="{p}"{s}/>'

def cut_rect_lb(x, y, w, h, corner=10, fill=CHIP, stroke=None, sw=1):
    """左下切角矩形 —— 面板本体用。"""
    p = f'M{x} {y} H{x+w} V{y+h} H{x+corner} L{x} {y+h-corner} Z'
    s = f' fill="{fill}"' if fill else ' fill="none"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw}"'
    return f'<path d="{p}"{s}/>'

def num_block(x, y, n, size=18, bg=SIGNAL, fg=ON, fs=11):
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{bg}"/>'
            f'<text x="{x+size/2}" y="{y+size/2+fs*0.35}" text-anchor="middle" '
            f'class="ui num" font-size="{fs}" font-weight="700" fill="{fg}">{esc(n)}</text>')

def txt(x, y, s, fs=13, fill=INK, weight="400", anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="ui" '
            f'font-size="{fs}" font-weight="{weight}" fill="{fill}">{esc(s)}</text>')

def en(x, y, s, fs=11, fill=INK2, weight="400", anchor="start", track=0.18):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="ui" font-size="{fs}" '
            f'font-weight="{weight}" fill="{fill}" letter-spacing="{track}em">{esc(s)}</text>')

def rule(x, y, w, color=RULE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="1" fill="{color}"/>'

def pin(x, y, n, r=9):
    """图内指针 —— 圆形编号，与 README 正文同号链接配对。"""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SIGNAL}"/>'
            f'<text x="{x}" y="{y+3.5}" text-anchor="middle" class="ui num" '
            f'font-size="11" font-weight="700" fill="{ON}">{esc(n)}</text>')

def leader(pts, color=SIGNAL, dash="3 3"):
    d = "M" + " L".join(f"{p[0]} {p[1]}" for p in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1" '
            f'stroke-dasharray="{dash}"/>')

def grid(w, h, pitch=96, op=0.035):
    paths = []
    x = pitch
    while x < w:
        paths.append(f"M{x} 0V{h}")
        x += pitch
    y = pitch
    while y < h:
        paths.append(f"M0 {y}H{w}")
        y += pitch
    return (f'<g stroke="{INK}" stroke-opacity="{op}" stroke-width="1">'
            f'<path d="{"".join(paths)}"/></g>')

def topbar(w, label, right):
    s = f'<rect x="0" y="0" width="{w}" height="46" fill="{STAGE}"/>'
    s += rule(0, 45, w)
    s += f'<rect x="48" y="12" width="22" height="22" fill="{SIGNAL}"/>'
    s += txt(59, 28, "R", fs=13, weight="700", fill=ON, anchor="middle")
    s += en(82, 28, label, fs=12, fill=INK, weight="700")
    s += en(w - 48, 28, right, fs=11, anchor="end")
    return s

def topleft(x, y, n, zh, en_txt):
    """段头。编号块**不带数字** —— 数字只留给跳转指针，避免两个编号体系混读。"""
    return (f'<rect x="{x}" y="{y}" width="18" height="18" fill="{SIGNAL}"/>' +
            txt(x + 26, y + 13, zh, fs=15, weight="700") +
            en(x + 26 + len(zh) * 15 + 14, y + 13, en_txt, fs=11))

ARROW_DEFS = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" '
              'markerHeight="6" orient="auto-start-reverse">'
              '<path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" '
              'stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')


def arr(x1, y1, x2, y2, color=INK2, sw=1.5):
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{sw}" '
            f'fill="none" marker-end="url(#ah)"/>')


# ================================================================ 图 1 闭环数据路线
def gen_pipeline():
    W, H = 1280, 480
    s = head(W, H, "RDD 数据路线",
             "世界观测 → 有界计算与存储 → 读取与检索 → 任务与动作 → 世界结果 → 学习反馈，六段闭环。")
    s += grid(W, H)
    s += topbar(W, "RDD · THE LOOP", "// DATA ROUTE")
    s += topleft(48, 76, 1, "共同的数据路线", "ONE ROUTE FOR EVERYTHING")

    bw, bh = 262, 96
    xs = [48, 342, 636, 930]
    y1, y2 = 126, 272

    top = [
        ("01", "世界观测", "WATCH",
         "取得自己、附近环境与基地资源的可靠状态", "区分当前 / 过期 / 未知"),
        ("02", "有界计算与存储", "COMPUTE",
         "规划长期目标，读取参数", "在有界范围内计算与落盘"),
        ("03", "读取与检索", "RETRIEVE",
         "记忆、经验、需求清单", "按当前任务检索，不全量灌入"),
        ("04", "任务与动作", "ACT",
         "动作脚本（AC）组合移动、采集、建造", "冲突动作由一处裁决"),
    ]
    bot = [
        ("05", "世界结果", "REALITY CHECK",
         "检查真实产出与后态", "工具返回成功 ≠ 目标完成"),
        ("06", "学习反馈", "LEARN + ADAPT",
         "学习者据此保留、改进或撤回方法", "经验回写进检索层"),
    ]

    def box(x, y, num, zh, et, l1, l2, fill=PANEL, accent=False):
        o = cut_rect(x, y, bw, bh, 12, fill, RULE)
        o += num_block(x + 20, y + 18, num)
        o += txt(x + 48, y + 31, zh, fs=16, weight="700")
        o += en(x + 48, y + 50, et, fs=10)
        o += txt(x + 20, y + 72, l1, fs=12, fill=INK2)
        o += txt(x + 20, y + 87, l2, fs=12, fill=INK2)
        if accent:
            o += f'<rect x="{x}" y="{y}" width="3" height="{bh}" fill="{SIGNAL}"/>'
        return o

    for i, st in enumerate(top):
        s += box(xs[i], y1, *st, fill=PANEL, accent=(i == 3))
        if i < 3:
            s += arr(xs[i] + bw + 8, y1 + bh / 2, xs[i] + bw + 24, y1 + bh / 2)

    s += arr(xs[3] + bw / 2, y1 + bh, xs[3] + bw / 2, y2 - 12)
    s += box(930, y2, *bot[0], fill=PANEL2, accent=True)
    s += arr(920, y2 + bh / 2, 904, y2 + bh / 2)
    s += box(636, y2, *bot[1], fill=PANEL2)
    s += arr(626, y2 + bh / 2, 610, y2 + bh / 2)

    yback = y2 + bh + 30
    s += (f'<path d="M{636+bw/2} {y2+bh} V{yback} H{48+bw/2} V{y1+bh+16}" '
          f'stroke="{SIGNAL}" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>')
    s += txt((48 + 636 + bw) / 2, yback - 10, "方法回到检索层，下一轮从更新的状态出发",
             fs=12, fill=SIGNAL, anchor="middle")

    # 图内指针（与 README 正文同号）
    s += leader([(178, y1), (178, y1 - 22)])
    s += pin(178, y1 - 32, 1)
    s += leader([(1192, y2 + 26), (1214, y2 + 26), (1214, y2 + 56)])
    s += pin(1214, y2 + 68, 2)
    s += leader([(88, yback), (88, yback + 20)])
    s += pin(88, yback + 30, 3)

    s += ARROW_DEFS + '</svg>'
    write("pipeline.svg", s)


# ================================================================ 图 2 UI 设计语言
def gen_ui_language():
    W, H = 1280, 640
    s = head(W, H, "RDD 界面设计语言",
             "终末地风格六条法则：单色强调、切角即按钮、编号块、拉宽英文、1px 细线、硬动效。")
    s += grid(W, H)
    s += topbar(W, "RDD · INTERFACE LANGUAGE", "// ENDFIELD-STYLE")
    s += topleft(48, 76, 1, "界面设计语言", "SIX RULES, ONE ACCENT")
    s += txt(48, 118, "游戏内与门面图共用同一套视觉语法。不是装饰，是可读性约定。",
             fs=14, fill=INK2)

    rules = [
        ("01", "单一强调色", "ONE ACCENT",
         "整屏只允许一个强调色，其余全是中性灰，", "靠明度分层，不靠色相"),
        ("02", "切角即按钮", "CUT = CLICKABLE",
         "右下切角是「可点」的形状语言。", "平面块用于显示，切角用于可点"),
        ("03", "编号块", "REAL NUMBERS",
         "01/02/03 编号块标段位，数字是真的，", "不是占位符 —— 段位顺序有语义"),
        ("04", "拉宽英文小字", "TRACKED CAPS",
         "英文小标拉宽字距做次级信息。", "中文承担语义，粗体优先给中文"),
        ("05", "1px 细线分区", "HAIRLINE RULES",
         "分区用 1px 细线，不用色块，不用阴影。", "线是版面的骨架"),
        ("06", "硬动效", "SHORT AND HARD",
         "切换短、位移硬、不回弹。", "动效用来解释层级，不用来表演"),
    ]
    for i, (n, zh, et, l1, l2) in enumerate(rules):
        col, row = i % 2, i // 2
        x = 48 + col * 320
        yy = 152 + row * 140
        s += cut_rect(x, yy, 296, 120, 10, PANEL, RULE)
        s += num_block(x + 18, yy + 18, n)
        s += txt(x + 46, yy + 31, zh, fs=15, weight="700")
        s += en(x + 46, yy + 50, et, fs=10)
        s += txt(x + 18, yy + 78, l1, fs=12, fill=INK2)
        s += txt(x + 18, yy + 96, l2, fs=12, fill=INK2)

    # 右栏组件大样
    rx = 712
    s += cut_rect(rx, 152, 520, 420, 14, PANEL, RULE)
    s += en(rx + 24, 184, "// COMPONENT SAMPLES", fs=11)
    s += rule(rx + 24, 198, 472)

    s += txt(rx + 24, 228, "按钮：平面 / 主操作", fs=13, weight="700")
    s += cut_rect(rx + 24, 242, 148, 40, 10, CHIP)
    s += txt(rx + 40, 267, "夜视", fs=13)
    s += cut_rect(rx + 184, 242, 148, 40, 10, SIGNAL)
    s += txt(rx + 200, 267, "原版附身", fs=13, weight="700", fill=ON)
    s += pin(rx + 356, 262, 2)

    s += txt(rx + 24, 326, "段头：编号块 + 拉宽英文小标", fs=13, weight="700")
    s += num_block(rx + 24, 340, 3)
    s += txt(rx + 50, 354, "跟随与记录", fs=15, weight="700")
    s += en(rx + 144, 354, "FOLLOW", fs=10)
    s += pin(rx + 54, 349, 3)
    s += pin(rx + 214, 349, 4)

    s += txt(rx + 24, 404, "分区：1px 细线 + 状态网格", fs=13, weight="700")
    s += rule(rx + 24, 418, 472)
    s += txt(rx + 24, 440, "相机", fs=12, fill=INK2)
    s += txt(rx + 76, 440, "未启用", fs=12)
    s += txt(rx + 268, 440, "附身", fs=12, fill=INK2)
    s += txt(rx + 312, 440, "未附身", fs=12)
    s += txt(rx + 24, 464, "夜视", fs=12, fill=INK2)
    s += txt(rx + 76, 464, "开", fs=12, fill=SIGNAL)
    s += pin(rx + 468, 412, 5)

    s += txt(rx + 24, 526, "强调色只此一色", fs=13, weight="700")
    sw = [("唯一强调", SIGNAL), ("控件", CHIP), ("抬升面", PANEL2), ("舞台", BG)]
    bx = rx + 24
    for lab, col in sw:
        s += f'<rect x="{bx}" y="536" width="14" height="14" fill="{col}" stroke="{RULE}"/>'
        s += txt(bx + 20, 547, lab, fs=11, fill=INK2)
        bx += 112
    s += pin(rx + 480, 543, 1)

    s += '</svg>'
    write("ui-language.svg", s)


# ================================================================ 图 3 游戏内面板
def gen_panel():
    W, H = 1280, 700
    s = head(W, H, "RDD 游戏内统一面板",
             "游戏内 RDD 统一面板门面级重绘：页签、编号段、切角按钮、状态网格。")
    s += grid(W, H)
    s += topbar(W, "RDD · IN-GAME PANEL", "// REDRAWN FROM THE REAL UI")
    s += topleft(48, 76, 1, "游戏内统一面板", "ONE WINDOW, PLUG-IN PAGES")

    PX, PY, PW, PH = 48, 122, 600, 560
    s += cut_rect_lb(PX, PY, PW, PH, 16, PANEL, RULE)
    s += f'<rect x="{PX}" y="{PY}" width="{PW}" height="2" fill="{SIGNAL}"/>'
    s += en(PX + 24, PY + 30, "// CAMERA", fs=11, fill=SIGNAL)
    s += txt(PX + 24, PY + 56, "相机", fs=20, weight="700")
    s += txt(PX + PW - 24, PY + 40, "02 / 04", fs=12, fill=INK2, anchor="end")
    s += rule(PX, PY + 66, PW)

    TY = PY + 78
    s += cut_rect(PX + 24, TY, 116, 30, 8, CHIP)
    s += txt(PX + 40, TY + 20, "01 About", fs=12, fill=INK2)
    s += cut_rect(PX + 150, TY, 116, 30, 8, SIGNAL)
    s += txt(PX + 166, TY + 20, "02 相机", fs=12, weight="700", fill=ON)
    s += pin(PX + 286, TY + 15, 1)

    bands = [
        ("01", "相机模式", "CAMERA",
         [("原版附身（稳定）", True), ("释放", False), ("回原位", False)]),
        ("02", "镜头调节", "LENS",
         [("夜视", False), ("离近", False), ("离远", False)]),
        ("03", "跟随与记录", "FOLLOW",
         [("牵引", False), ("录像", False), ("全部关闭", False)]),
        ("04", "收尾", "SHUTDOWN",
         [("关闭面板", False)]),
    ]
    by = PY + 126
    for i, (n, zh, et, btns) in enumerate(bands):
        s += num_block(PX + 24, by, n)
        s += txt(PX + 50, by + 14, zh, fs=14, weight="700")
        s += en(PX + 50 + len(zh) * 14 + 12, by + 14, et, fs=10)
        bx = PX + 24
        for label, primary in btns:
            w = 40 + len(label) * 13
            s += cut_rect(bx, by + 26, w, 34, 9, SIGNAL if primary else CHIP)
            s += txt(bx + 16, by + 48, label, fs=12,
                     weight="700" if primary else "400", fill=ON if primary else INK)
            bx += w + 10
        if i == 0:
            # 段位编号块旁：说明「段位有语义」
            s += pin(PX + 50 + len(zh) * 14 + 66, by + 9, 2)
        if i == 1:
            # 切角按钮旁：说明「切角就是按钮」
            s += pin(bx - 4, by + 43, 3)
        if i == 2:
            # 段头三件套旁：说明「编号块定段位」
            s += pin(PX + 50 + len(zh) * 14 + 74, by + 9, 4)
        by += 96

    # 底部 1px 线 + 2x2 状态网格
    s += rule(PX + 24, PY + PH - 76, PW - 48)
    cells = [("相机", "未启用"), ("机位", "—"), ("附身", "未附身"), ("夜视", "开")]
    for i, (k, v) in enumerate(cells):
        cx = PX + 24 + (i % 2) * 280
        cy = PY + PH - 54 + (i // 2) * 24
        s += txt(cx, cy, k, fs=12, fill=INK2)
        s += txt(cx + 52, cy, v, fs=12, fill=SIGNAL if v == "开" else INK)
    s += pin(PX + 548, PY + PH - 58, 5)

    # 右栏：指针说明（编号与 README 正文链接配对）
    RX = 704
    notes = [
        (1, "页签即入口", "加载哪个模块就多一页。", "点页签切页，游戏不暂停。"),
        (2, "段位有语义", "01–04 不是装饰编号，", "对应操作顺序：模式 → 镜头 → 跟随 → 收尾。"),
        (3, "切角就是按钮", "右下切角是可点的形状语言，", "平面块不可点。"),
        (4, "段头三件套", "编号块 + 粗体中文 + 拉宽英文，", "构成一套稳定的段头语法。"),
        (5, "底部就是状态", "相机 / 机位 / 附身 / 夜视 四项常驻，", "一眼看出当前态，不用进子菜单。"),
    ]
    ny = 132
    for n, zh, l1, l2 in notes:
        s += pin(RX + 10, ny + 10, n)
        s += txt(RX + 30, ny + 15, zh, fs=15, weight="700")
        s += txt(RX + 30, ny + 38, l1, fs=12, fill=INK2)
        s += txt(RX + 30, ny + 56, l2, fs=12, fill=INK2)
        s += rule(RX, ny + 74, 528)
        ny += 100

    s += '</svg>'
    write("ui-panel.svg", s)


# ================================================================ 图 4 监测台结构
def gen_monitor():
    W, H = 1280, 610
    s = head(W, H, "RDD 监测台",
             "监测台九个分区三十四页：AI 上下文、任务链、世界与资产、环境与基建、AC 动作脚本、学习与经验、工具与观测、实验统计，以及运行与文档。")
    s += grid(W, H)
    s += topbar(W, "RDD · MONITORING STATION", "// 34 PAGES IN 9 ZONES")
    s += topleft(48, 76, 1, "监测台", "EVERYTHING THE AGENT DID, READABLE")
    s += txt(48, 116, "把游戏里发生的每一条事件摊开：AI 实际收到了什么、任务链走到哪、经验学到没学到。",
             fs=14, fill=INK2)

    zones = [
        ("①", "AI 上下文", "AGENT CONTEXT", "6 页",
         "规划 / 执行 / 复盘三路上下文，", "历史对话与 Token 消耗速率"),
        ("②", "任务链", "TASK CHAIN", "5 页",
         "主线三层树、支线与日常、", "粘性需求、断点与缺口"),
        ("③", "世界与资产", "WORLD + ASSETS", "4 页",
         "资产事实、资产语义、", "世界事实、经济与开关"),
        ("④", "环境与基建", "ENV AND INFRA", "3 页",
         "环境块、基建语义事件、", "世界地图（目前只有设计）"),
        ("⑤", "AC 动作脚本", "ACTION SCRIPTS", "3 页",
         "步骤树、事件流、", "运行记录"),
        ("⑥", "学习与经验", "LEARNING", "4 页",
         "经验库内容、经验链数据流、", "统一队列、携带器判定"),
        ("⑦", "工具与观测", "TOOLS AND TRACING", "4 页",
         "工具原文、工具能力目录、", "工具面归属、埋点"),
        ("⑧", "实验统计", "EXPERIMENTS", "1 页",
         "AI × 目标交叉表，死亡 / 行动", "/ AC / 学习四组曲线"),
        ("附", "运行与文档", "RUN AND DOCS", "4 页",
         "连接诊断、项目介绍、", "文档索引、归档清单"),
    ]

    x0, y0, gx, gy, ch = 48, 150, 20, 16, 92
    cw = (1184 - 2 * gx) // 3
    for i, (n, zh, et, cnt, l1, l2) in enumerate(zones):
        col, row = i % 3, i // 3
        x = x0 + col * (cw + gx)
        y = y0 + row * (ch + gy)
        s += cut_rect(x, y, cw, ch, 10, PANEL, RULE)
        s += txt(x + 18, y + 32, n, fs=17, weight="700", fill=SIGNAL)
        s += txt(x + (52 if n != "附" else 44), y + 30, zh, fs=15, weight="700")
        s += en(x + (52 if n != "附" else 44), y + 48, et, fs=9)
        s += txt(x + cw - 18, y + 30, cnt, fs=13, fill=INK2, anchor="end")
        s += txt(x + 18, y + 68, l1, fs=11, fill=INK2)
        s += txt(x + 18, y + 84, l2, fs=11, fill=INK2)

    by = y0 + 3 * (ch + gy) + 8
    s += cut_rect(48, by, 1184, 74, 12, PANEL2, RULE)
    s += en(72, by + 26, "// SOURCES", fs=11, fill=INK)
    srcs = ["rdd.jsonl", "context.jsonl", "taskchain_snapshot", "side_task_*",
            "acx.jsonl", "experience-*.jsonl", "tools.jsonl", "instrumentation.jsonl"]
    sx = 72
    for sc in srcs:
        w = 22 + len(sc) * 6
        s += f'<rect x="{sx}" y="{by+40}" width="{w}" height="18" fill="{TAG}"/>'
        s += txt(sx + 6, by + 53, sc, fs=10, fill=INK2)
        sx += w + 8
    s += pin(1204, by + 24, 1)

    s += '</svg>'
    write("monitor-map.svg", s)



# ================================================================ 入口导览（三个通道）

def gen_entry_arrows():
    """三个单列箭头图 —— 放进 README 表格的每一格顶部。

    ★ 为什么不把箭头画在一张大图里再靠像素对齐：
      GitHub 的 Markdown/HTML 表格是**按内容自动分列**的，`width="33%"` 与
      `<colgroup>` 都不生效（实测 colgroup 被忽略，列宽由文字长度决定）。
      所以大图里的箭头横坐标无法与表格列稳定对齐 —— 文字一改就错位。
      把箭头放进单元格后，箭头与它指向的入口同属一格，对齐由浏览器保证。

    产出：assets/entry-arrow-1.svg / -2.svg / -3.svg（同一模板，只换编号与配色）
    """
    W, H = 240, 96
    names = [("1", SIGNAL), ("2", SIGNAL), ("3", SIGNAL)]
    for n, color in names:
        s = head(W, H, f"入口 {n}", f"指向第 {n} 个通道入口")
        s += f'<rect width="{W}" height="{H}" fill="{BG}"/>'
        # 上缘一道 1px 分区线，与整图语言一致
        s += rule(0, 0, W, RULE)
        # 编号块（左侧）
        s += num_block(16, 14, n, size=30, fs=17)
        s += en(16, 68, "ENTRY", fs=10, fill=INK2)
        # 大号向下箭头（实心三角 + 竖干），居中偏右，不与任何文字重叠
        cx = 168
        s += (f'<path d="M{cx - 5} 20 V58" stroke="{color}" stroke-width="9" '
              f'stroke-linecap="butt" fill="none"/>')
        s += (f'<path d="M{cx - 20} 56 L{cx + 20} 56 L{cx} 84 Z" fill="{color}"/>')
        # 箭头左侧的引导小字（在竖干左侧，不压箭头）
        s += en(cx - 34, 42, "GO", fs=11, fill=INK2, anchor="end")
        s += en(cx - 34, 58, "BELOW", fs=11, fill=INK2, anchor="end")
        s += '</svg>'
        write(f"entry-arrow-{n}.svg", s)



def gen_entry_map():
    """入口导览图 —— 三个通道的"分流箭头"。

    解决什么问题：README 首屏原来只有三行文字列表，读者容易直接划过去，
    没意识到自己该走哪条通道。这张图把三个入口画成**从一条横线分叉下来的
    三支向下的箭头**，箭头正下方就是 README 里对应的入口行，视觉上直接指路。

    ★ 图里放不了可点击链接（GitHub 以 <img> 渲染 SVG，内部 <a> 会被过滤），
      所以图上只给编号与名称，README 正文用同号链接承担跳转。
    """
    W, H = 1280, 320
    s = head(W, H, "RDD 入口导览：按你的身份选一条",
             "你是玩家、要看代码、还是带着 AI？三支箭头指向三个通道，箭头下方对应 README 的三个入口。")
    s += grid(W, H)
    s += topbar(W, "RDD · PICK YOUR PATH", "// THREE CHANNELS")

    # ---- 布局：顶栏(0-46) → 卡片(62-150) → 分流横线 → 箭头 → 落点提示
    # 卡片顶边必须在顶栏之下，否则会被顶栏压住。
    CARD_Y, CARD_H = 64, 88
    BAR_Y = CARD_Y + CARD_H + 18      # 横线所在 y
    # 箭头 x 必须与 README 表格三列的真实中心对齐。
    # 这三个值是实测 GitHub 渲染后表格竖分隔线换算回 SVG 坐标的结果：
    #   表格分隔线 x = 145/424/703/982（截图像素）→ 列中心 284.5/563.5/842.5
    #   SVG 渲染宽度 903 → 折算回 1280 宽的 SVG 坐标 = 244.5/640/1035.5
    # 改成等分的 1/6、1/2、5/6 会偏 ~30px —— GitHub 表格是按内容自动分列，
    # 不吃 width="33%"。改 README 表格列宽时必须重新量一遍这里。
    xs = [245, 640, 1036]
    s += txt(48, BAR_Y - 24, "你是", fs=15, weight="700")
    s += en(48, BAR_Y - 4, "WHO ARE YOU", fs=10)
    s += f'<rect x="48" y="{BAR_Y}" width="1184" height="3" fill="{SIGNAL}"/>'

    # ---- 三支箭头：横线向下分叉，末端是三角箭头
    TIP_Y = BAR_Y + 76
    for cx in xs:
        # 竖干
        s += (f'<path d="M{cx} {BAR_Y + 3} V{TIP_Y - 16}" stroke="{SIGNAL}" '
              f'stroke-width="3" fill="none"/>')
        # 三角箭头（向下指）
        s += (f'<path d="M{cx - 13} {TIP_Y - 18} L{cx + 13} {TIP_Y - 18} L{cx} {TIP_Y} Z" '
              f'fill="{SIGNAL}"/>')

    # ---- 三个入口牌（箭头上方的标签）
    cards = [
        ("1", "展示通道", "你在这一页", "PLAYER / LOOK", INK),
        ("2", "开发者通道", "去 DEVELOPER.md", "DEVELOPER / CODE", INK),
        ("3", "AI 通道", "去 AI-ENTRY.md", "AI / AGENT", INK),
    ]
    for (n, name, dest, et, _), cx in zip(cards, xs):
        bw, bh = 280, CARD_H
        bx, by = cx - bw // 2, CARD_Y
        s += cut_rect(bx, by, bw, bh, 12, PANEL2, RULE)
        s += num_block(bx + 20, by + 20, n, size=28, fs=16)
        s += txt(bx + 60, by + 34, name, fs=17, weight="700")
        s += en(bx + 60, by + 56, et, fs=10)
        s += txt(bx + 60, by + 74, dest, fs=11, fill=SIGNAL)

    # ---- 箭头下方的落点标签：指向下面表格每格顶部的箭头图
    for (n, name, dest, _, _), cx in zip(cards, xs):
        s += txt(cx, TIP_Y + 28, "↓ 下表对应格", fs=12, fill=INK2, anchor="middle")

    s += '</svg>'
    write("entry-map.svg", s)


# ================================================================ 图 5 仓库拓扑


def gen_banner():
    """Hero —— 终末地风格。项目定位以 2026-12 新口径为准：
    本体 = AI 自主管理大型项目的工程 harness；Minecraft = 压力测试场。"""
    W, H = 1280, 360
    s = head(W, H, "RDD · Restart Developmental Doer",
             "本体是一个「AI 自主管理大型项目」的工程 harness；Minecraft 是它的压力测试场。")
    s += grid(W, H)
    s += topbar(W, "RDD · AGENT RUNTIME", "// PROJECT FACADE")

    s += f'<rect x="48" y="80" width="18" height="18" fill="{SIGNAL}"/>'
    s += txt(74, 93, "项目定位", fs=15, weight="700")
    s += en(150, 93, "WHAT IT IS", fs=11)

    s += txt(48, 146, "本体是 AI 自主管理", fs=38, weight="700")
    s += txt(48, 192, "大型项目的工程 harness", fs=38, weight="700")
    s += txt(48, 232, "Minecraft 是它的压力测试场", fs=26, weight="700", fill=SIGNAL)

    s += rule(48, 252, 620)
    s += txt(48, 276, "人 = 架构师 + 授权者 + 最终验收；AI = 执行层：拆批、写码、验证、集成、记录。",
             fs=13, fill=INK2)
    s += txt(48, 298, "「自主」指执行层自主，不是「人不管」。游戏内产生的一切只是副产物。",
             fs=13, fill=INK2)

    # 底部真实数字条
    nums = [("10", "小时连续无人值守"), ("3", "次随机重开到达地狱"),
            ("53/128/42", "图谱节点 / 关系 / 决策"), ("1296", "条公开事件样本")]
    bx = 48
    for n, lab in nums:
        s += f'<rect x="{bx}" y="316" width="2" height="30" fill="{SIGNAL}"/>'
        s += txt(bx + 12, 332, n, fs=17, weight="700", fill=SIGNAL)
        s += txt(bx + 12, 348, lab, fs=11, fill=INK2)
        bx += 160

    # 右侧：两层结构缩略
    rx, ry, rw = 720, 78, 512
    s += cut_rect(rx, ry, rw, 108, 12, PANEL, RULE)
    s += f'<rect x="{rx}" y="{ry}" width="{rw}" height="2" fill="{SIGNAL}"/>'
    s += en(rx + 22, ry + 26, "// LAYER 1 · HARNESS (THE BODY)", fs=10, fill=SIGNAL)
    s += txt(rx + 22, ry + 52, "指令树 + 多模型分工", fs=15, weight="700")
    s += txt(rx + 22, ry + 76, "宪法 / 项目指针 / 压缩指针 / 岗位卡 / 工具规范", fs=11, fill=INK2)
    s += txt(rx + 22, ry + 94, "架构决策 · 实现 · 验证 · 集成 · 记录", fs=11, fill=INK2)

    s += cut_rect(rx, ry + 124, rw, 108, 12, PANEL2, RULE)
    s += en(rx + 22, ry + 150, "// LAYER 2 · MINECRAFT (THE TESTBED)", fs=10, fill=SIGNAL)
    s += txt(rx + 22, ry + 176, "游戏内 runtime", fs=15, weight="700")
    s += txt(rx + 22, ry + 200, "无 OP · 无创造 · 无外挂；随机、饥饿、怪物与死亡惩罚", fs=11, fill=INK2)
    s += txt(rx + 22, ry + 218, "检验长程自主执行靠不靠谱 —— 完成只认世界后态", fs=11, fill=INK2)

    # 层间连接
    s += (f'<path d="M{rx+rw/2} {ry+108} V{ry+124}" stroke="{SIGNAL}" stroke-width="1.5" '
          f'fill="none" marker-end="url(#ah)"/>')

    s += ARROW_DEFS + '</svg>'
    write("banner.svg", s)


def gen_two_layers():
    """两层结构图 —— 本体与试验场的分工，以及贯穿两层的验证六级。"""
    W, H = 1280, 660
    s = head(W, H, "RDD 两层结构",
             "外置 harness 是本体（指令与工具、多模型分工、单人架构师授权验收）；游戏内 runtime 是压力测试场；"
             "验证六级证据贯穿两层，完成只认最后一级。")
    s += grid(W, H)
    s += topbar(W, "RDD · ARCHITECTURE", "// TWO LAYERS, ONE VERIFY CHAIN")
    s += f'<rect x="48" y="76" width="18" height="18" fill="{SIGNAL}"/>'
    s += txt(74, 89, "两层结构", fs=15, weight="700")
    s += en(148, 89, "BODY AND TESTBED", fs=11)
    s += txt(48, 122, "「自主」指执行层自主，不是「人不管」。人始终是架构师、授权者与最终验收。",
             fs=13, fill=INK2)

    # 第一层：harness
    s += cut_rect(48, 148, 880, 210, 14, PANEL, RULE)
    s += f'<rect x="48" y="148" width="880" height="2" fill="{SIGNAL}"/>'
    s += en(72, 176, "// LAYER 1 · HARNESS — THE BODY", fs=10, fill=SIGNAL)
    s += txt(72, 202, "外置 harness（本体）：AI 怎么被组织起来", fs=17, weight="700")

    # 指针树
    s += txt(72, 230, "指针树：按需展开，不把整库灌进上下文", fs=12, fill=INK)
    tree = [("宪法", "5 条：实机验证第一", "先查后写 / 记录"),
            ("项目指针", "RDD · Agene · DSH", "各有唯一入口"),
            ("压缩指针", "进游戏 / 写码", "记录 / 多 AI 合作"),
            ("岗位卡", "多模型分工", "决策 / 实现 / 验证"),
            ("工具与技能", "registry 目录", "按需展开")]
    for i, (t, d1, d2) in enumerate(tree):
        x = 72 + i * 168
        s += cut_rect(x, 244, 156, 56, 8, PANEL2, RULE)
        s += txt(x + 12, 264, t, fs=12, weight="700")
        s += txt(x + 12, 282, d1, fs=9, fill=INK2)
        s += txt(x + 12, 294, d2, fs=9, fill=INK2)
    # 树连线
    s += rule(72, 238, 828, RULE)
    for i in range(5):
        s += (f'<path d="M{72+i*168+78} {238} V232" stroke="{RULE}" stroke-width="1" fill="none"/>')

    s += txt(72, 324, "分工", fs=12, fill=INK)
    s += txt(72, 344, "架构决策 → 实现 → 验证 → 集成 → 记录", fs=13, weight="700")
    s += txt(560, 324, "授权边界", fs=12, fill=INK)
    s += txt(560, 344, "单人架构师授权与验收；自主 = 执行层自主", fs=13, fill=INK2)
    s += pin(900, 176, 1)

    # 验证六级（竖排阶梯）
    LV = [("源码", "SOURCE"), ("测试", "TEST"), ("构建", "BUILD"),
          ("安装", "INSTALL"), ("实际调用", "INVOKE"), ("世界后态", "WORLD STATE")]
    lx = 956
    s += cut_rect(lx, 148, 276, 210, 14, PANEL2, RULE)
    s += en(lx + 20, 176, "// VERIFY CHAIN", fs=10, fill=SIGNAL)
    s += txt(lx + 20, 198, "验证六级证据", fs=15, weight="700")
    s += txt(lx + 20, 216, "完成只认最后一级", fs=11, fill=INK2)
    for i, (zh, en_t) in enumerate(LV):
        y = 232 + i * 20
        last = (i == len(LV) - 1)
        col = SIGNAL if last else INK2
        s += f'<rect x="{lx+20}" y="{y}" width="{276-40}" height="16" ' \
             f'fill="{PANEL if not last else "none"}"/>'
        if last:
            s += f'<rect x="{lx+20}" y="{y}" width="{276-40}" height="16" fill="none" ' \
                 f'stroke="{SIGNAL}" stroke-width="1"/>'
        s += txt(lx + 28, y + 12, f"{i+1} {zh}", fs=11, weight="700" if last else "400", fill=col)
        s += en(lx + 120, y + 12, en_t, fs=9, fill=col)
    s += pin(lx + 256, 172, 2)

    # 第二层：Minecraft
    s += cut_rect(48, 380, 880, 200, 14, PANEL2, RULE)
    s += f'<rect x="48" y="380" width="880" height="2" fill="{SIGNAL}"/>'
    s += en(72, 408, "// LAYER 2 · MINECRAFT — THE TESTBED", fs=10, fill=SIGNAL)
    s += txt(72, 434, "游戏内 runtime（试验场）：长程自主生存", fs=17, weight="700")

    s += txt(72, 464, "约束", fs=12, fill=INK)
    s += txt(72, 484, "无 OP · 无创造 · 无外挂", fs=13, weight="700")
    s += txt(72, 506, "随机世界 · 饥饿 · 怪物 · 死亡惩罚", fs=12, fill=INK2)

    s += txt(340, 458, "跑过什么（项目记录口径）", fs=12, fill=INK)
    facts = [("10 小时", "连续无人值守"), ("3 次", "随机重开到达地狱"),
             ("约 50k", "上下文滚动窗口"), ("上百小时", "可追踪行为日志")]
    for i, (a, b) in enumerate(facts):
        x = 340 + (i % 2) * 200
        y = 500 + (i // 2) * 40
        s += txt(x, y, a, fs=16, weight="700", fill=SIGNAL)
        s += txt(x, y + 16, b, fs=10, fill=INK2)

    s += txt(740, 464, "证据去哪看", fs=12, fill=INK)
    s += txt(740, 484, "EXPERIMENTS.md · data-samples/", fs=11, fill=INK2)
    s += txt(740, 504, "38 分钟 1296 事件 + 61 秒录屏", fs=11, fill=INK2)
    s += pin(900, 408, 3)

    # 层间连接
    s += (f'<path d="M488 {358} V380" stroke="{SIGNAL}" stroke-width="2" fill="none" '
          f'marker-end="url(#ah)"/>')
    s += txt(504, 374, "游戏内产生的一切只是副产物；证据、方法论与工程纪律才是本体",
             fs=11, fill=SIGNAL)

    # 底部：瓶颈
    s += cut_rect(48, 600, 1184, 44, 10, PANEL, RULE)
    s += txt(72, 628, "两个真实瓶颈", fs=12, weight="700", fill=SIGNAL)
    s += txt(190, 628, "① 长线 AI 的意图与人类不一致：缺代价意识、身体意识与时间感",
             fs=12, fill=INK2)
    s += txt(760, 628, "② 外置 harness 的指令与工具会腐烂：长线遵循度下降", fs=12, fill=INK2)

    s += ARROW_DEFS + '</svg>'
    write("two-layers.svg", s)


def gen_verify():
    """验证六级 —— 独立成图：源码→测试→构建→安装→实际调用→世界后态。"""
    W, H = 1280, 340
    s = head(W, H, "RDD 验证六级", "源码 → 测试 → 构建 → 安装 → 实际调用 → 世界后态。完成只认最后一级。")
    s += grid(W, H)
    s += topbar(W, "RDD · VERIFICATION", "// COMPLETION MEANS THE LAST LEVEL")
    s += f'<rect x="48" y="76" width="18" height="18" fill="{SIGNAL}"/>'
    s += txt(74, 89, "验证六级证据", fs=15, weight="700")
    s += en(198, 89, "SIX LEVELS", fs=11)

    LV = [("源码", "SOURCE", "写出来了"), ("测试", "TEST", "跑过了"),
          ("构建", "BUILD", "编得过"), ("安装", "INSTALL", "装得上"),
          ("实际调用", "INVOKE", "被真的调过"), ("世界后态", "WORLD STATE", "世界真的变了")]
    bw = 176
    for i, (zh, en_t, note) in enumerate(LV):
        x = 48 + i * 196
        last = (i == len(LV) - 1)
        s += cut_rect(x, 118, bw, 108, 10, PANEL2 if last else PANEL,
                      SIGNAL if last else RULE, 2 if last else 1)
        s += txt(x + 18, 150, f"{i+1}", fs=20, weight="700", fill=SIGNAL if last else INK2)
        s += txt(x + 18, 180, zh, fs=15, weight="700")
        s += en(x + 18, 200, en_t, fs=9)
        s += txt(x + 18, 218, note, fs=11, fill=INK2)
        if not last:
            s += arr(x + bw + 6, 172, x + bw + 18, 172)

    s += cut_rect(48, 248, 1184, 72, 10, PANEL2, RULE)
    s += txt(72, 272, "为什么要有六级", fs=13, weight="700", fill=SIGNAL)
    s += txt(72, 294,
             "工具返回成功 ≠ 游戏目标完成。只认「世界后态」这一级，前五级都只是必要条件。",
             fs=13, fill=INK2)
    s += txt(72, 312,
             "公开仓的每个结论都要能指回这一串的某一级；指不回去的，写「未验证」，不写「已完成」。",
             fs=12, fill=INK2)

    s += '</svg>'
    write("verify-levels.svg", s)


def gen_repo():
    """四仓分工图 —— 以 2026-12 口径为准：harness / 源码 / 公开文档 / 门面。"""
    W, H = 1280, 560
    s = head(W, H, "RDD 四仓分工",
             "rdd-harness 是本体（指令与工具）；minecraft-numen 是代码投影证明；"
             "rdd-docs-public 是记录与展示；本仓是导航与状态。私有 rdd-docs 是维护主库。")
    s += grid(W, H)
    s += topbar(W, "RDD · FOUR REPOS", "// ONE BODY, THREE PROOFS")
    s += f'<rect x="48" y="76" width="18" height="18" fill="{SIGNAL}"/>'
    s += txt(74, 89, "四个仓分别是什么", fs=15, weight="700")
    s += en(250, 89, "READ THEM IN ORDER", fs=11)

    repos = [
        ("1", "rdd-harness", "本体 · 指令与工具",
         "先读它的 AGENTS.md（指针树）、registry.json（工具目录）、上传纪律。",
         "理解「AI 怎么被组织起来」—— 这是交付物本身。"),
        ("2", "minecraft-numen", "代码投影证明",
         "从 SOURCE-MAP.md 的目录表进；看 RDD 模块，不看上游 Numen 引擎。",
         "文档里的架构在代码上实现过的证据。"),
        ("3", "rdd-docs-public", "记录与展示",
         "arch_overview → arch_flows → arch_focus 按目标展开。",
         "脱敏架构知识层；正文在 架构/ 与 施工/。"),
        ("4", "restart-developmental-doer", "导航与状态",
         "你正在读的这页 + STATUS + EXPERIMENTS。",
         "本仓。门面不是任何一层，只是导航。"),
    ]
    cw, gap, cy, chh = 281, 20, 118, 186
    for i, (n, name, role, l1, l2) in enumerate(repos):
        x = 48 + i * (cw + gap)
        s += cut_rect(x, cy, cw, chh, 12, PANEL, RULE)
        s += num_block(x + 18, cy + 18, n)
        s += txt(x + 44, cy + 32, name, fs=12, weight="700")
        s += txt(x + 18, cy + 62, role, fs=13, weight="700", fill=SIGNAL)
        s += txt(x + 18, cy + 90, l1[:16], fs=11, fill=INK2)
        s += txt(x + 18, cy + 106, l1[16:], fs=11, fill=INK2)
        s += txt(x + 18, cy + 130, l2[:16], fs=11, fill=INK2)
        s += txt(x + 18, cy + 146, l2[16:], fs=11, fill=INK2)
        s += pin(x + cw - 24, cy + 22, 1 if i == 3 else 0) if i == 3 else ""

    s += cut_rect(48, 332, 1184, 92, 12, PANEL2, RULE)
    s += num_block(70, 352, 5)
    s += txt(96, 366, "私有主库 rdd-docs", fs=14, weight="700")
    s += txt(96, 390, "含原证与全部原始日志，不在公开范围。公开层是脱敏后的稳定线，不承诺可复算。",
             fs=12, fill=INK2)
    s += txt(96, 408, "另有本地运行时：监测台（观测面，127.0.0.1:8776）、rdd_timeline / learner_evidence / numencam MCP。",
             fs=12, fill=INK2)

    s += cut_rect(48, 440, 1184, 96, 12, PANEL, RULE)
    s += en(72, 466, "// READ ORDER", fs=10, fill=SIGNAL)
    order = ["1 AGENTS.md", "2 AI-ENTRY.md", "3 harness 指针树", "4 源码目录表", "5 公开设计", "6 状态与实验"]
    ox = 72
    for i, o in enumerate(order):
        w = 28 + len(o) * 7
        s += f'<rect x="{ox}" y="{478}" width="{w}" height="22" fill="{TAG}"/>'
        s += txt(ox + 8, 494, o, fs=11, fill=INK2)
        ox += w + 8
        if i < len(order) - 1:
            s += txt(ox - 2, 494, "→", fs=11, fill=SIGNAL)
            ox += 14

    s += '</svg>'
    write("repo-topology.svg", s)


def gen_ledger():
    """证据台账 —— 全部用项目记录口径里的真数字。"""
    W, H = 1280, 400
    s = head(W, H, "RDD 证据台账",
             "长程实跑与公开样本的真实数字，以及统一验证口径：端到端闭环约 1/4 已验证。")
    s += grid(W, H)
    s += topbar(W, "RDD · EVIDENCE LEDGER", "// PROJECT RECORD, NOT A GUARANTEE")
    s += f'<rect x="48" y="76" width="18" height="18" fill="{SIGNAL}"/>'
    s += txt(74, 89, "证据台账", fs=15, weight="700")
    s += en(150, 89, "NUMBERS, NOT PROMISES", fs=11)

    nums = [
        ("10", "小时", "连续无人值守", "HOURS UNATTENDED"),
        ("3", "次", "随机重开到达地狱", "RUNS TO NETHER"),
        ("1296", "条", "公开事件时间线", "PUBLIC EVENTS"),
        ("61", "秒", "实机录屏样本", "RECORDING"),
    ]
    for i, (n, unit, label, et) in enumerate(nums):
        x = 48 + i * 232
        s += cut_rect(x, 118, 212, 130, 12, PANEL, RULE)
        s += en(x + 20, 144, et, fs=9)
        s += txt(x + 20, 196, n, fs=44, weight="700", fill=SIGNAL)
        w = len(n) * 26
        s += txt(x + 24 + w, 196, unit, fs=13, fill=INK2)
        s += txt(x + 20, 220, label, fs=12, fill=INK)
        s += txt(x + 20, 238, "项目记录口径，原证未公开", fs=10, fill=INK2)

    # 右侧：公开可跑索引
    rx = 984
    s += cut_rect(rx, 118, 248, 130, 12, PANEL2, RULE)
    s += en(rx + 20, 144, "// ARCH GRAPH (RUNNABLE)", fs=9)
    s += txt(rx + 20, 182, "53", fs=30, weight="700", fill=SIGNAL)
    s += txt(rx + 62, 182, "节点", fs=12, fill=INK2)
    s += txt(rx + 108, 182, "128", fs=30, weight="700", fill=SIGNAL)
    s += txt(rx + 156, 182, "关系", fs=12, fill=INK2)
    s += txt(rx + 20, 220, "42", fs=30, weight="700", fill=SIGNAL)
    s += txt(rx + 62, 220, "条决策", fs=12, fill=INK2)
    s += txt(rx + 20, 240, "node cli.mjs arch_overview", fs=9, fill=INK2)

    # 统一口径
    s += cut_rect(48, 268, 1184, 112, 12, PANEL2, RULE)
    s += txt(72, 296, "统一口径（2026-12-05）", fs=13, weight="700", fill=SIGNAL)
    rows = [
        ("框架类型 / 架构", "已在代码层完整实现过", SIGNAL),
        ("端到端闭环", "约 1/4 已验证，3/4 的模块与场景仍未验", DANGER),
        ("长程实跑", "10 小时是单次记录，不是中位数", INK2),
        ("公开样本", "38 分钟那次与 10 小时那次不是同一段", INK2),
    ]
    for i, (k, v, col) in enumerate(rows):
        x = 72 + (i % 2) * 584
        y = 322 + (i // 2) * 30
        s += txt(x, y, k, fs=12, fill=INK2)
        s += txt(x + 120, y, v, fs=12, weight="700" if col != INK2 else "400", fill=col)

    s += '</svg>'
    write("ledger-board.svg", s)





if __name__ == "__main__":
    if "--check" in sys.argv:
        check_all()
    else:
        gen_banner()
        gen_two_layers()
        gen_verify()
        gen_pipeline()
        gen_ui_language()
        gen_panel()
        gen_monitor()
        gen_repo()
        gen_ledger()
        gen_entry_map()
        gen_entry_arrows()
