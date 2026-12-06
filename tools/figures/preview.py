#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把门面 README 渲染成本地预览页（GitHub 风格的近似），用来检查排版与图片加载。

只支持本仓 README 实际用到的语法：标题 / 段落 / 列表 / 有序列表 / 引用 / 表格 /
图片 / 链接 / 粗体 / 行内 code / 水平线 / 原始 HTML 块。
"""
import io, os, re, sys, html, tempfile

# 仓库根 = 本文件上两级（tools/figures/preview.py -> 仓库根）
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "README.md")
OUT = os.path.join(tempfile.gettempdir(), "rdd-readme-preview.html")
BASE = "file:///" + ROOT.replace("\\", "/") + "/"

CSS = """
body{margin:0;background:#0d1117;color:#e6edf3;
 font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",-apple-system,system-ui,sans-serif;
 font-size:16px;line-height:1.65}
.page{max-width:980px;margin:0 auto;padding:32px 48px 80px}
h1{font-size:2em;padding-bottom:.3em;border-bottom:1px solid #30363d;margin:24px 0 16px}
h2{font-size:1.5em;padding-bottom:.3em;border-bottom:1px solid #21262d;margin:28px 0 16px}
h3{font-size:1.25em;margin:24px 0 12px}
p{margin:0 0 16px}
a{color:#58a6ff;text-decoration:none}
a:hover{text-decoration:underline}
code{background:#21262d;padding:.2em .4em;border-radius:6px;font-size:85%}
blockquote{margin:0 0 16px;padding:0 1em;color:#9198a1;border-left:.25em solid #3d444d}
hr{height:.25em;background:#21262d;border:0;margin:24px 0}
table{border-collapse:collapse;margin:0 0 16px;display:block;overflow:auto;max-width:100%}
th,td{border:1px solid #3d444d;padding:6px 13px}
th{background:#161b22;font-weight:600}
tr:nth-child(2n){background:#161b22}
img{max-width:100%;display:block;margin:8px 0 16px}
li{margin:.25em 0}
ul,ol{padding-left:2em;margin:0 0 16px}
p[align=center]{text-align:center}
"""


def inline(t):
    # 行内 HTML 锚点（<a id="x"></a>）必须原样保留，不能被转义成文本。
    # GitHub 会把它渲染成不可见的锚点元素；这里做同样的处理。
    anchors = []

    def _stash(m):
        anchors.append(m.group(0))
        return f"\x00A{len(anchors) - 1}\x00"

    t = re.sub(r'<a\s+id="[^"]+"\s*>\s*</a>', _stash, t)
    t = html.escape(t, quote=False)
    t = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)',
               lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}">', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',
               lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<!\w)`([^`]+)`', r'<code>\1</code>', t)
    for i, a in enumerate(anchors):
        t = t.replace(f"\x00A{i}\x00", a)
    return t


def convert(md):
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]

        # 原始 HTML 块（<p align=...>、<a id=...> 等）
        # table 要整块透传：GitHub 会把 <table>…</table> 当成一个 HTML 块渲染，
        # 如果在这里被转义成文字，本地预览就会与真实渲染不一致。
        m = re.match(r'^<(p|a|div|details|summary|table)\b', ln)
        if m:
            block = [ln]
            tag = m.group(1)
            i += 1
            while i < len(lines) and not re.match(rf'^</{tag}>', lines[i]):
                block.append(lines[i])
                i += 1
            if i < len(lines):
                block.append(lines[i])
                i += 1
            out.append("\n".join(block))
            continue

        if not ln.strip():
            i += 1
            continue

        if ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:])}</h3>")
            i += 1
            continue
        if ln.startswith("## "):
            out.append(f"<h2>{inline(ln[3:])}</h2>")
            i += 1
            continue
        if ln.startswith("# "):
            out.append(f"<h1>{inline(ln[2:])}</h1>")
            i += 1
            continue
        if re.match(r'^-{3,}$', ln):
            out.append("<hr>")
            i += 1
            continue

        # 表格
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i+1]):
            head = [c.strip() for c in ln.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tb = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>")
            continue

        # 引用
        if ln.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:])
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(buf)) + "</p></blockquote>")
            continue

        # 列表
        if re.match(r'^[-*] ', ln) or re.match(r'^\d+\. ', ln):
            ordered = bool(re.match(r'^\d+\. ', ln))
            items, buf = [], []
            while i < len(lines) and (re.match(r'^[-*] ', lines[i]) or re.match(r'^\d+\. ', lines[i])):
                t = re.sub(r'^([-*] |\d+\. )', '', lines[i])
                if re.match(r'^[-*] ', lines[i]) and not ordered:
                    buf.append(t)
                else:
                    if buf:
                        items.append("<li>" + inline(" ".join(buf)) + "</li>")
                        buf = []
                    items.append("<li>" + inline(t) + "</li>")
                i += 1
            if buf:
                items.append("<li>" + inline(" ".join(buf)) + "</li>")
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue

        # 段落
        buf = [ln]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r'^(#{1,3} |> |[-*] |\d+\. |\|)', lines[i]) and not lines[i].startswith("<"):
            buf.append(lines[i])
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def main():
    md = io.open(SRC, encoding="utf-8").read()
    body = convert(md)
    # 把相对图片路径补成绝对 file:// 以便本地预览加载
    body = re.sub(r'src="(?!https?:|file:|data:)([^"]+)"', r'src="' + BASE + r'\1"', body)
    page = (f"<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
            f"<title>README 预览</title><style>{CSS}</style></head><body>"
            f"<div class='page'>{body}</div></body></html>")
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote", OUT, len(page), "bytes")
    # 统计引用的本地资源
    for m in sorted(set(re.findall(r'src="([^"]+)"', body))):
        if m.startswith("file:"):
            p = m[7:].lstrip("/").replace("/", "\\")
            print(("  OK   " if os.path.exists(p) else "  MISS ") + p)


if __name__ == "__main__":
    main()
