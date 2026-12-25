#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""company-intel 报告自检脚本（scorecard）。

用法:
    python scripts/scorecard.py examples/sample_report.md
    python scripts/scorecard.py report.md --json

检查一份报告是否满足模板要求：关键区块、来源标注、检索日期、
真实性结论、置信度、本地权威来源核查、免责声明、表格字段非空等。
满分 100 分，<70 分视为不合格（退出码 1）。
支持中文 / 英文 / 日语 / 韩语 / 法语 / 俄语 / 德语报告（按章节标题自动识别）。
纯标准库，无第三方依赖。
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


# 各语言模板的固定章节标题（与 references/template-*.md、SKILL.md 一一对应）
LANGS = {
    "zh": {
        "label": "中文",
        "date": r"(检索日期|截至)\s*[：:]\s*\d{4}[-/年]\d{1,2}[-/月]\d{1,2}",
        "verdict": r"真实性结论\s*[：:]\s*[ABCD]",
        "confidence": r"(?:数据)?置信度\s*[：:]\s*(?:高|中|低)",
        "sections": [
            ("工商基础信息", 8), ("真实性核验", 10), ("融资轮次", 6), ("股权关系", 6),
            ("在招岗位", 12), ("面试常见问题", 6), ("上班制度与福利", 6),
            ("本地权威来源", 8), ("免责声明", 6),
        ],
        "empty_fields": ["公司名字", "注册时间", "注册资本", "法定代表人", "公司地址", "人员规模", "是否上市"],
        "cats": [("校招", ["校招"]), ("实习", ["实习"]), ("社招", ["社招"])],
        "jobs_section": "在招岗位",
        "posted": r"(发布(于|时间|日期)?|更新(于|日期)|截至\s*20\d{2})",
        "eligibility": ["门槛"],
        "interview_section": "面试常见问题",
        "general": ["通用"],
        "local_heading": "本地权威来源",
        "local_status": ["已取得", "部分取得", "未取得", "取得"],
    },
    "en": {
        "label": "English",
        "date": r"(Retrieved|As of)\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"(Verdict|Credibility grade|Trust grade|Trust rating)\s*[：:]\s*[ABCD]\b",
        "confidence": r"(?:Data\s+)?Confidence\s*[：:]\s*(High|Medium|Low)",
        "sections": [
            ("Business Registration", 8), ("Credibility", 10), ("Funding", 6), ("Ownership", 6),
            ("Open Roles", 12), ("Interview", 6), ("Working Hours", 6),
            ("Local Sources", 8), ("Disclaimer", 6),
        ],
        "empty_fields": ["Company name", "Founded", "Registered capital", "Legal representative",
                         "Address", "Headcount", "Public"],
        "cats": [("Campus", ["Campus"]), ("Internship", ["Internship"]), ("Full-time", ["Full-time"])],
        "jobs_section": "Open Roles",
        "posted": r"(Posted|Updated|As of\s+\d{4})",
        "eligibility": ["Eligibility"],
        "interview_section": "Interview",
        "general": ["General"],
        "local_heading": "Local Sources",
        "local_status": ["Obtained", "Partial", "Not obtained", "obtained"],
    },
    "ja": {
        "label": "日本語",
        "date": r"調査日\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"信頼性判定\s*[：:]\s*[ABCD]",
        "confidence": r"データ信頼度\s*[：:]\s*(高|中|低)",
        "sections": [
            ("企業基本情報", 8), ("信頼性検証", 10), ("資金調達", 6), ("資本関係", 6),
            ("募集職種", 12), ("面接の頻出質問", 6), ("勤務制度・福利厚生", 6),
            ("現地の信頼できる情報源", 8), ("免責事項", 6),
        ],
        "empty_fields": ["会社名", "設立", "資本金", "代表者", "所在地", "従業員数", "上場"],
        "cats": [("新卒", ["新卒"]), ("インターン", ["インターン"]), ("中途", ["中途"])],
        "jobs_section": "募集職種",
        "posted": r"(掲載日|更新日|記載なし|時点)",
        "eligibility": ["応募資格"],
        "interview_section": "面接の頻出質問",
        "general": ["一般質問"],
        "local_heading": "現地の信頼できる情報源",
        "local_status": ["取得", "未取得", "一部"],
    },
    "ko": {
        "label": "한국어",
        "date": r"조회일\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"신뢰성 판정\s*[：:]\s*[ABCD]",
        "confidence": r"데이터 신뢰도\s*[：:]\s*(높음|중간|낮음)",
        "sections": [
            ("기업 기본 정보", 8), ("신뢰성 검증", 10), ("자금 조달", 6), ("지분 관계", 6),
            ("채용 공고", 12), ("면접 빈출 질문", 6), ("근무 제도 및 복리후생", 6),
            ("현지 신뢰 출처", 8), ("면책 조항", 6),
        ],
        "empty_fields": ["회사명", "설립", "자본금", "대표자", "주소", "직원 수", "상장"],
        "cats": [("신입", ["신입"]), ("인턴", ["인턴"]), ("경력", ["경력"])],
        "jobs_section": "채용 공고",
        "posted": r"(게시일|미표기|기준)",
        "eligibility": ["지원 자격"],
        "interview_section": "면접 빈출 질문",
        "general": ["일반"],
        "local_heading": "현지 신뢰 출처",
        "local_status": ["확보", "미확보"],
    },
    "fr": {
        "label": "Français",
        "date": r"Date de recherche\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"Fiabilité\s*[：:]\s*[ABCD]",
        "confidence": r"Confiance des données\s*[：:]\s*(Élevée|Moyenne|Faible)",
        "sections": [
            ("Informations sur l'entreprise", 8), ("Vérification de la crédibilité", 10),
            ("Financement", 6), ("Actionnariat", 6), ("Postes ouverts", 12),
            ("Questions d'entretien", 6), ("Horaires et avantages", 6),
            ("Vérification des sources locales", 8), ("Avertissement", 6),
        ],
        "empty_fields": ["Nom de l'entreprise", "Fondée", "Capital", "Représentant",
                         "Adresse", "Effectif", "Cotée"],
        "cats": [("Jeunes diplômés", ["Jeunes diplômés"]), ("Stage", ["Stage"]), ("CDI", ["CDI"])],
        "jobs_section": "Postes ouverts",
        "posted": r"(Publié|Mis à jour|Non précisé)",
        "eligibility": ["Éligibilité"],
        "interview_section": "Questions d'entretien",
        "general": ["Général"],
        "local_heading": "Vérification des sources locales",
        "local_status": ["Obtenue", "Partielle", "Non obtenue"],
    },
    "ru": {
        "label": "Русский",
        "date": r"Дата проверки\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"Вердикт\s*[：:]\s*[ABCD]",
        "confidence": r"Достоверность данных\s*[：:]\s*(Высокая|Средняя|Низкая)",
        "sections": [
            ("Регистрационные данные", 8), ("Проверка надёжности", 10), ("Финансирование", 6),
            ("Структура собственности", 6), ("Вакансии", 12), ("Вопросы на собеседовании", 6),
            ("Условия работы и льготы", 6), ("Проверка местных источников", 8),
            ("Отказ от ответственности", 6),
        ],
        "empty_fields": ["Название компании", "Дата основания", "Уставный капитал",
                         "Генеральный директор", "Адрес", "Численность", "Листинг"],
        "cats": [("Выпускники", ["Выпускники"]), ("Стажировка", ["Стажировка"]),
                 ("Опытные специалисты", ["Опытные специалисты"])],
        "jobs_section": "Вакансии",
        "posted": r"(Опубликовано|Не указано)",
        "eligibility": ["Требования"],
        "interview_section": "Вопросы на собеседовании",
        "general": ["Общие"],
        "local_heading": "Проверка местных источников",
        "local_status": ["Получено", "Частично", "Не получено"],
    },
    "de": {
        "label": "Deutsch",
        "date": r"Abgerufen am\s*[：:]\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}",
        "verdict": r"Urteil\s*[：:]\s*[ABCD]",
        "confidence": r"Datenvertrauen\s*[：:]\s*(Hoch|Mittel|Niedrig)",
        "sections": [
            ("Unternehmensdaten", 8), ("Glaubwürdigkeitsprüfung", 10), ("Finanzierung", 6),
            ("Beteiligungen", 6), ("Offene Stellen", 12), ("Vorstellungsgespräch", 6),
            ("Arbeitszeiten und Benefits", 6), ("Prüfung lokaler Quellen", 8),
            ("Haftungsausschluss", 6),
        ],
        "empty_fields": ["Firmenname", "Gegründet", "Stammkapital", "Geschäftsführer",
                         "Adresse", "Mitarbeiterzahl", "Börsennotiert"],
        "cats": [("Berufseinsteiger", ["Berufseinsteiger"]), ("Praktikum", ["Praktikum"]),
                 ("Berufserfahrene", ["Berufserfahrene"])],
        "jobs_section": "Offene Stellen",
        "posted": r"(Veröffentlicht|Nicht angegeben)",
        "eligibility": ["Eignung"],
        "interview_section": "Vorstellungsgespräch",
        "general": ["Allgemeine"],
        "local_heading": "Prüfung lokaler Quellen",
        "local_status": ["Erhalten", "Teilweise", "Nicht erhalten"],
    },
}

SOURCE_RE = re.compile(r"(来源|出典|情報源|출처|sources?|источник\w*|quelle\w*)\s*[：:]", re.I)
EMPTY_TOKENS = ("", "-", "—", "…", "...", "N/A", "n/a")


def detect_lang(text: str) -> str:
    """按各语言模板的固定章节标题命中数识别语言；命中不足时按文字脚本兜底。"""
    scores = {}
    for lang, cfg in LANGS.items():
        scores[lang] = sum(1 for name, _ in cfg["sections"] if name in text)
    best = max(scores, key=scores.get)
    if scores[best] >= 2:
        return best
    kana = len(re.findall(r"[\u3040-\u30ff]", text))
    hangul = len(re.findall(r"[\uac00-\ud7af]", text))
    cyr = len(re.findall(r"[\u0400-\u04ff]", text))
    han = len(re.findall(r"[\u4e00-\u9fff]", text))
    if kana >= 20:
        return "ja"
    if hangul >= 20:
        return "ko"
    if cyr >= 30:
        return "ru"
    if han >= 30:
        return "zh"
    low = text.lower()
    fr = sum(low.count(w) for w in ["fiabilité", "entreprise", "vérification", "sources locales",
                                    "postes ouverts", "avertissement", "entretien", "actionnariat"])
    de = sum(low.count(w) for w in ["glaubwürdigkeit", "unternehmen", "prüfung", "lokale quellen",
                                    "offene stellen", "haftungsausschluss", "vorstellungsgespräch",
                                    "beteiligungen", "stammkapital"])
    if fr > de and fr >= 3:
        return "fr"
    if de > fr and de >= 3:
        return "de"
    return "en"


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
    """取标题（以 '## ' 开头）包含 keyword 的二级小节正文（到下一个 '## ' 为止）。"""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and keyword in line:
            start = i
            break
    if start is None:
        return ""
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return "\n".join(lines[start:end])


def check(text: str):
    items = []
    lang = detect_lang(text)
    cfg = LANGS[lang]
    is_zh = lang == "zh"

    def add(zh_name, en_name, weight, ok, zh_hint="", en_hint=""):
        name = zh_name if is_zh else en_name
        hint = (zh_hint if is_zh else en_hint) if not ok else ""
        items.append((name, weight, bool(ok), hint))

    # 1) 检索日期
    add("检索日期带具体年月日", "Retrieval date (YYYY-MM-DD)", 8,
        re.search(cfg["date"], text, flags=re.I),
        zh_hint="顶部缺少「检索日期：YYYY-MM-DD」",
        en_hint="Top of report missing a concrete date (YYYY-MM-DD)")

    # 2) 真实性等级
    add("给出真实性结论（A/B/C/D）", "Verdict given (A/B/C/D)", 10,
        re.search(cfg["verdict"], text, flags=re.I),
        zh_hint="缺少「真实性结论：A/B/C/D」",
        en_hint="Missing verdict line with A/B/C/D")

    # 3) 置信度
    add("给出数据置信度（高/中/低）", "Data confidence given (High/Medium/Low)", 8,
        re.search(cfg["confidence"], text, flags=re.I),
        zh_hint="缺少「数据置信度：高/中/低」",
        en_hint="Missing data-confidence line")

    # 4) 必需区块
    for name, weight in cfg["sections"]:
        ok = name in text
        add(f"含「{name}」区块", f"Contains '{name}' section", weight, ok,
            zh_hint=f"缺少「{name}」章节",
            en_hint=f"Missing '{name}' section")

    # 5) 来源标注数量
    src_count = len(SOURCE_RE.findall(text))
    add(f"来源标注（≥5 处，当前 {src_count}）", f"Source annotations (>=5, found {src_count})", 10,
        src_count >= 5,
        zh_hint="来源标注过少，关键数据可能没有溯源",
        en_hint="Too few source annotations; key facts may be unsourced")

    # 6) 关键字段非空
    empty = []
    for row in table_rows(text):
        if len(row) < 2:
            continue
        label = row[0]
        low_label = label.lower()
        for key in cfg["empty_fields"]:
            if key.lower() in low_label and (not row[1].strip() or row[1].strip() in EMPTY_TOKENS):
                empty.append(label)
    add("工商关键字段已填写", "Registration key fields filled", 10, not empty,
        zh_hint="以下字段为空：" + "、".join(sorted(set(empty))),
        en_hint="Empty fields: " + ", ".join(sorted(set(empty))))

    # 7) 岗位分三类
    low_text = text.lower()
    for cat_label, keys in cfg["cats"]:
        ok = any(k.lower() in low_text for k in keys)
        add(f"岗位含「{cat_label}」类", f"Roles include '{cat_label}'", 4, ok,
            zh_hint=f"缺少「{cat_label}」岗位",
            en_hint=f"Missing '{cat_label}' roles")

    # 8) 岗位区块质量：发布时间、门槛判断
    jobs = section(text, cfg["jobs_section"])
    add("岗位含发布时间/更新日期", "Roles include posting/update date", 4,
        jobs and re.search(cfg["posted"], jobs, flags=re.I),
        zh_hint="岗位没写发布时间，页面没写也要写「未标注发布时间（检索日 YYYY-MM-DD 在招）」",
        en_hint="Roles need a posting date (if none: 'posted: not stated (open as of YYYY-MM-DD)')")
    add("岗位含门槛判断（年级/学历/院校）", "Roles include Eligibility", 4,
        jobs and any(k.lower() in jobs.lower() for k in cfg["eligibility"]),
        zh_hint="岗位缺少「门槛判断」（大一能不能投、卡不卡院校、要不要硕士）",
        en_hint="Roles need an eligibility call (year in school / degree / work authorization / visa)")

    # 9) 面试题含通用题
    interview = section(text, cfg["interview_section"])
    add("面试题含「通用题」", "Interview includes 'General' questions", 4,
        interview and any(k.lower() in interview.lower() for k in cfg["general"]),
        zh_hint="面试题缺「通用题」（自我介绍/为什么这家/职业规划，即使样本少也要给 3 条）",
        en_hint="Interview section needs general questions (>=3, even with thin samples)")

    # 10) 本地权威来源核查（必须写清取到没有 / 拿不到的原因）
    local = section(text, cfg["local_heading"])
    local_ok = bool(local) and len(local) >= 60 and any(s in local for s in cfg["local_status"])
    add("本地权威来源核查已填写（含取得/未取得）", "Local-sources check filled in (obtained / not obtained)", 8,
        local_ok,
        zh_hint="缺少「本地权威来源核查」或没写「已取得/未取得」及原因；拿不到当地官方源必须说明",
        en_hint="Missing or empty local-sources check; must state what was obtained or why not")

    total_w = sum(w for _, w, _, _ in items)
    earned = sum(w for _, w, ok, _ in items if ok)
    score = round(100 * earned / total_w) if total_w else 0
    return score, items, lang


def main():
    _configure_stdout()
    ap = argparse.ArgumentParser(description="company-intel report self-check")
    ap.add_argument("report", help="markdown report path")
    ap.add_argument("--json", action="store_true", help="output JSON")
    args = ap.parse_args()

    try:
        with open(args.report, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"读取失败 / cannot read: {e}")
        sys.exit(2)

    score, items, lang = check(text)
    if args.json:
        print(json.dumps({
            "score": score,
            "passed": score >= 70,
            "language": lang,
            "items": [{"name": n, "weight": w, "ok": ok, "hint": h} for n, w, ok, h in items],
        }, ensure_ascii=False, indent=2))
    else:
        zh = lang == "zh"
        head = (f"报告自检得分: {score}/100  ({'合格' if score >= 70 else '不合格，需补全'})  [语言: {lang}]"
                if zh else
                f"Report score: {score}/100  ({'PASS' if score >= 70 else 'FAIL, please fill gaps'})  [language: {lang}]")
        print(head)
        print("-" * 56)
        for name, w, ok, hint in items:
            mark = "PASS" if ok else "FAIL"
            line = f"[{mark}] {name} ({w})"
            if hint:
                line += f"  <- {hint}"
            print(line)
    sys.exit(0 if score >= 70 else 1)


if __name__ == "__main__":
    main()
