#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""简历与 JD 关键词命中率粗算（gap.py）。

用法:
    python scripts/gap.py jd.txt resume.txt
    python scripts/gap.py --jd "JD文本..." --resume "简历文本..."

说明:
- 内置一份常见技能词表（嵌入式/硬件、软件、数据/AI、通用）。
- 输出：命中的关键词、缺口关键词、命中率（按 JD 中出现的词表关键词计）。
- 只是粗算，不能替代人工判断；词表外的技能词需人工补充。
- 纯标准库，无第三方依赖。
"""
from __future__ import annotations

import argparse
import re
import sys

# 词表：可按你投的岗位方向自行增删。全部小写匹配（英文），中文原样。
SKILLS = {
    "嵌入式/硬件": [
        "stm32", "arm", "cortex", "keil", "c语言", "c++", "rtos", "freertos",
        "hal库", "标准库", "gpio", "pwm", "定时器", "中断", "uart", "串口",
        "i2c", "spi", "adc", "dma", "can", "modbus", "pid", "电机控制",
        "pcb", "altium", "ad", "嘉立创", "示波器", "逻辑分析仪", "linux",
        "树莓派", "ros", "ros2", "slam", "路径规划", "传感器", "imu",
    ],
    "软件/后端": [
        "python", "java", "go", "rust", "mysql", "redis", "linux", "git",
        "docker", "k8s", "微服务", "http", "tcp", "多线程", "并发", "算法",
        "数据结构", "设计模式", "shell", "nginx", "restful", "sql",
    ],
    "数据/AI": [
        "pytorch", "tensorflow", "yolo", "opencv", "cnn", "transformer",
        "nlp", "机器学习", "深度学习", "目标检测", "图像分类", "模型部署",
        "onnx", "量化", "剪枝", "pandas", "numpy", "sql", "数据分析",
        "数据标注", "数据清洗", "端侧部署", "cuda", "边缘计算",
    ],
    "前端/客户端": [
        "html", "css", "javascript", "typescript", "vue", "react", "小程序",
        "android", "ios", "flutter", "uni-app", "node.js", "webpack",
    ],
    "测试/运维": [
        "pytest", "selenium", "jmeter", "接口测试", "自动化测试", "linux",
        "shell", "ci/cd", "jenkins", "性能测试", "压力测试", "测试用例",
    ],
    "通用/软技能": [
        "沟通", "团队协作", "英语", "文档", "出差", "加班", "抗压",
        "实习", "应届", "本科", "硕士", "竞赛", "开源", "github",
    ],
}

# 技能词的同义/大小写统一（防止 "STM32" 匹配失败）
def norm(s: str) -> str:
    return s.lower()


def extract(text: str, vocab: list[str]):
    t = norm(text)
    found = []
    for w in vocab:
        if norm(w) in t:
            found.append(w)
    return found


def all_vocab():
    out = []
    for ws in SKILLS.values():
        out.extend(ws)
    # 去重保序
    seen = set()
    uniq = []
    for w in out:
        if w not in seen:
            seen.add(w)
            uniq.append(w)
    return uniq


def analyze(jd: str, resume: str):
    vocab = all_vocab()
    jd_hits = extract(jd, vocab)
    res_hits = set(extract(resume, vocab))
    hit = [w for w in jd_hits if w in res_hits]
    gap = [w for w in jd_hits if w not in res_hits]
    rate = (len(hit) / len(jd_hits) * 100) if jd_hits else 0.0
    return jd_hits, hit, gap, rate


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="简历 vs JD 关键词命中率粗算")
    ap.add_argument("--jd", help="JD 文本（与 jd_file 二选一）")
    ap.add_argument("--resume", help="简历文本（与 resume_file 二选一）")
    ap.add_argument("jd_file", nargs="?", help="JD 文本文件路径")
    ap.add_argument("resume_file", nargs="?", help="简历文本文件路径")
    args = ap.parse_args()

    jd = args.jd
    resume = args.resume
    if args.jd_file:
        jd = open(args.jd_file, "r", encoding="utf-8").read()
    if args.resume_file:
        resume = open(args.resume_file, "r", encoding="utf-8").read()
    if not jd or not resume:
        ap.error("需要同时提供 JD 和简历（文件路径或 --jd/--resume 文本）")

    jd_hits, hit, gap, rate = analyze(jd, resume)
    if not jd_hits:
        print("JD 中未识别到内置词表中的关键词（可补充词表后重试）")
        return

    print(f"JD 命中技能词: {len(jd_hits)} 个 | 简历覆盖: {len(hit)} 个 | 命中率: {rate:.1f}%")
    print("-" * 56)
    print("已覆盖: " + ("、".join(hit) if hit else "（无）"))
    print("缺口  : " + ("、".join(gap) if gap else "（无）"))
    print("-" * 56)
    print("提示: 缺口词不要直接写进简历；先确认自己是否真的具备，没有就补小作品再写。")


if __name__ == "__main__":
    main()
