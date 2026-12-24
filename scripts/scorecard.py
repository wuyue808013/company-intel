#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""company-intel 报告自检脚本（scorecard）。

用法:
    python scripts/scorecard.py examples/sample_report.md
    python scripts/scorecard.py report.md --json

检查一份报告是否满足模板要求：关键区块、来源标注、检索日期、
真实性结论、置信度、免责声明、表格字段非空等。满分 100 分，<70 分
视为不合格（退出码 1）。纯标准库，无第三方依赖。
"""
from __future__ import annotations

import argparse
import json
import re
import sys


def _configure_stdout():
    """Windows 终端常是 GBK，避免中文输出乱码。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


REQUIRED_SECTIONS = [
    ("工商基础信息", 8),
    ("真实性核验", 10),
    ("融资轮次", 6),
    ("股权关系", 6),
    ("在招岗位", 12),
    ("面试常见问题", 6),
    ("上班制度与福利", 6),
    ("免责声明", 6),
]

AVOID_EMPTY_FIELDS = [
    "公司名字", "注册时间", "注册资本", "法定代表人",
    "公司地址", "人员规模", "是否上市",
]


def table_rows(text: str):
    """抽取所有 markdown 表格行，返回每行单元格列表。"""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c or "") for c in cells if c):
            continue
        rows.append(cells)
    return rows


def section(text: str, keyword: str) -> str:
    """取包含 keyword 的二级小节正文（到下一个 '## ' 为止）。"""
    idx = text.find(keyword)
    if idx < 0:
        return ""
    nxt = text.find("\n## ", idx + len(keyword))
    return text[idx:] if nxt < 0 else text[idx:nxt]


def check(text: str):
    items = []
    t = text

    # 1) 日期
    has_date = bool(re.search(r"(检索日期|截至)\s*[：:]\s*\d{4}[-/年]\d{1,2}[-/月]\d{1,2}", t))
    items.append(("检索日期带具体年月日", 8, has_date, "顶部缺少「检索日期：YYYY-MM-DD」" if not has_date else ""))

    # 2) 真实性等级
    grade = re.search(r"真实性结论\s*[：:]\s*[ABCD]", t) or re.search(r"真实性结论.{0,20}[ABCD]\s*可信|真实性结论.{0,20}高风险", t)
    items.append(("给出真实性结论（A/B/C/D）", 10, bool(grade),
                  "缺少「真实性结论：A/B/C/D」" if not grade else ""))

    # 3) 置信度
    conf = re.search(r"(数据)?置信度\s*[：:]\s*(高|中|低)", t)
    items.append(("给出数据置信度（高/中/低）", 8, bool(conf),
                  "缺少「数据置信度：高/中/低」" if not conf else ""))

    # 4) 必需区块
    for name, weight in REQUIRED_SECTIONS:
        ok = name in t
        items.append((f"含「{name}」区块", weight, ok, f"缺少「{name}」章节" if not ok else ""))

    # 5) 来源标注数量
    src_count = len(re.findall(r"(来源|source)\s*[：:]", t, flags=re.I))
    ok = src_count >= 5
    items.append((f"来源标注（≥5 处，当前 {src_count}）", 10, ok,
                  "来源标注过少，关键数据可能没有溯源" if not ok else ""))

    # 6) 关键字段非空
    empty = []
    for row in table_rows(t):
        if len(row) < 2:
            continue
        label = row[0]
        for key in AVOID_EMPTY_FIELDS:
            if key in label and (not row[1].strip() or row[1].strip() in ("-", "—", "…", "N/A")):
                empty.append(label)
    ok = not empty
    items.append(("工商关键字段已填写", 10, ok,
                  "以下字段为空：" + "、".join(sorted(set(empty))) if not ok else ""))

    # 7) 岗位分三类
    for cat in ("校招", "实习", "社招"):
        ok = cat in t
        items.append((f"岗位含「{cat}」类", 4, ok, f"缺少「{cat}」岗位" if not ok else ""))

    # 8) 岗位区块质量：发布时间、门槛判断
    jobs = section(t, "在招岗位")
    pub = bool(re.search(r"(发布(于|时间|日期)?|更新(于|日期)|截至\s*20\d{2})", jobs))
    items.append(("岗位含发布时间/更新日期", 4, pub,
                  "岗位没写发布时间，页面没写也要写「未标注发布时间（检索日 YYYY-MM-DD 在招）」" if not pub else ""))
    threshold = "门槛" in jobs
    items.append(("岗位含门槛判断（年级/学历/院校）", 4, threshold,
                  "岗位缺少「门槛判断」（大一能不能投、卡不卡院校、要不要硕士）" if not threshold else ""))

    # 9) 面试题含通用题
    interview = section(t, "面试常见问题")
    generic = "通用" in interview
    items.append(("面试题含「通用题」", 4, generic,
                  "面试题缺「通用题」（自我介绍/为什么这家/职业规划，即使样本少也要给 3 条）" if not generic else ""))

    total_w = sum(w for _, w, _, _ in items)
    earned = sum(w for _, w, ok, _ in items if ok)
    score = round(100 * earned / total_w) if total_w else 0
    return score, items


def main():
    _configure_stdout()
    ap = argparse.ArgumentParser(description="company-intel 报告自检")
    ap.add_argument("report", help="markdown 报告路径")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出")
    args = ap.parse_args()

    try:
        with open(args.report, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"读取失败: {e}")
        sys.exit(2)

    score, items = check(text)
    if args.json:
        print(json.dumps({
            "score": score,
            "passed": score >= 70,
            "items": [{"name": n, "weight": w, "ok": ok, "hint": h} for n, w, ok, h in items],
        }, ensure_ascii=False, indent=2))
    else:
        print(f"报告自检得分: {score}/100  ({'合格' if score >= 70 else '不合格，需补全'})")
        print("-" * 56)
        for name, w, ok, hint in items:
            mark = "PASS" if ok else "FAIL"
            line = f"[{mark}] {name} ({w}分)"
            if hint:
                line += f"  <- {hint}"
            print(line)
    sys.exit(0 if score >= 70 else 1)


if __name__ == "__main__":
    main()
