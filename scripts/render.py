#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 company-intel 的 Markdown 报告转成单文件 HTML（可打印为 PDF）。

用法:
    python scripts/render.py report.md
    python scripts/render.py report.md -o report.html
    python scripts/render.py report.md --title "XX公司情报报告"

纯标准库，支持：标题、表格、列表、引用、代码块、粗体、行内代码、链接、分隔线。
输出为浅色主题、A4 打印友好。
"""
from __future__ import annotations

import argparse
import html
import re
import sys

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body {
  margin: 0 auto; padding: 40px 28px 60px; max-width: 920px;
  background: #ffffff; color: #1f2328;
  font-family: "Microsoft YaHei", "PingFang SC", "Segoe UI", Arial, sans-serif;
  font-size: 15px; line-height: 1.75;
}
h1 { font-size: 26px; border-bottom: 2px solid #d0d7de; padding-bottom: 8px; margin: 8px 0 14px; }
h2 { font-size: 20px; margin: 30px 0 10px; padding-left: 10px; border-left: 4px solid #0969da; }
h3 { font-size: 16.5px; margin: 20px 0 8px; }
blockquote {
  margin: 10px 0; padding: 8px 14px; background: #f6f8fa;
  border-left: 4px solid #d0d7de; color: #57606a;
}
blockquote p { margin: 2px 0; }
table { border-collapse: collapse; width: 100%; margin: 10px 0 16px; font-size: 14px; }
th, td { border: 1px solid #d0d7de; padding: 6px 10px; text-align: left; vertical-align: top; }
th { background: #f6f8fa; font-weight: 600; }
tr:nth-child(even) td { background: #fbfcfd; }
code { background: #f3f4f6; padding: 1px 5px; border-radius: 3px; font-size: 13px; }
pre { background: #f6f8fa; padding: 12px 14px; border-radius: 6px; overflow-x: auto; }
pre code { background: none; padding: 0; }
ul, ol { padding-left: 24px; }
li { margin: 3px 0; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 22px 0; }
a { color: #0969da; }
strong { color: #0f172a; }
@media print {
  body { max-width: none; padding: 0; font-size: 12px; }
  h2 { break-after: avoid; }
  table, blockquote { break-inside: avoid; }
}
"""


def inline_format(s: str) -> str:
    """行内元素：先转义，再处理行内代码 / 粗体 / 链接。"""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return s


def split_cells(line: str):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep_row(line: str) -> bool:
    cells = split_cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c)


def convert(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # 代码块
        if stripped.startswith("```"):
            buf = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # 跳过结束 ```
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue

        # 标题
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline_format(m.group(2).strip())}</h{level}>")
            i += 1
            continue

        # 分隔线
        if re.fullmatch(r"-{3,}|\*{3,}", stripped):
            out.append("<hr>")
            i += 1
            continue

        # 引用块
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            inner = "<br>".join(inline_format(x) for x in buf if x != "")
            out.append(f"<blockquote><p>{inner}</p></blockquote>")
            continue

        # 表格
        if stripped.startswith("|") and i + 1 < n and lines[i + 1].strip().startswith("|"):
            header = split_cells(lines[i])
            if is_sep_row(lines[i + 1]):
                i += 2
            else:
                i += 1
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_cells(lines[i]))
                i += 1
            html_rows = ["<table>", "<thead><tr>"]
            html_rows += [f"<th>{inline_format(c)}</th>" for c in header]
            html_rows.append("</tr></thead><tbody>")
            for r in rows:
                html_rows.append("<tr>" + "".join(f"<td>{inline_format(c)}</td>" for c in r) + "</tr>")
            html_rows.append("</tbody></table>")
            out.append("\n".join(html_rows))
            continue

        # 无序 / 有序列表
        if re.match(r"^\s*[-*+]\s+", line) or re.match(r"^\s*\d+[.)]\s+", line):
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            tag = "ol" if ordered else "ul"
            pat = r"^\s*\d+[.)]\s+(.*)$" if ordered else r"^\s*[-*+]\s+(.*)$"
            items = []
            while i < n:
                mm = re.match(pat, lines[i])
                if not mm:
                    break
                items.append(f"<li>{inline_format(mm.group(1).strip())}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue

        # 普通段落（合并连续非空、非特殊行）
        para = []
        while i < n:
            cur = lines[i]
            st = cur.strip()
            if not st or st.startswith(("#", ">", "|", "```")) or re.fullmatch(r"-{3,}|\*{3,}", st):
                break
            if re.match(r"^\s*[-*+]\s+", cur) or re.match(r"^\s*\d+[.)]\s+", cur):
                break
            para.append(st)
            i += 1
        if para:
            out.append("<p>" + "<br>".join(inline_format(x) for x in para) + "</p>")

    return "\n".join(out)


def build_html(md: str, title: str) -> str:
    body = convert(md)
    t = html.escape(title)
    return (
        "<!DOCTYPE html>\n<html lang=\"zh-CN\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{t}</title>\n<style>{CSS}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    ap = argparse.ArgumentParser(description="Markdown 报告转单文件 HTML")
    ap.add_argument("source", help="markdown 文件路径")
    ap.add_argument("-o", "--output", help="输出 html 路径（默认同名 .html）")
    ap.add_argument("--title", help="HTML 标题（默认取首个 # 标题）")
    args = ap.parse_args()

    try:
        with open(args.source, "r", encoding="utf-8") as f:
            md = f.read()
    except OSError as e:
        print(f"读取失败: {e}")
        sys.exit(2)

    title = args.title
    if not title:
        m = re.search(r"^#\s+(.+)$", md, flags=re.M)
        title = m.group(1).strip() if m else "企业情报报告"

    html_text = build_html(md, title)
    out_path = args.output or re.sub(r"\.md$", "", args.source) + ".html"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_text)
    print(f"已生成: {out_path}")


if __name__ == "__main__":
    main()
