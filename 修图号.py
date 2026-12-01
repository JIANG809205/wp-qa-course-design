# -*- coding: utf-8 -*-
"""修正图号：第 2 章状态图改为 2.3；第 6 章按出现顺序重排。"""

import io

P = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
t = io.open(P, encoding="utf-8").read()


def rep(old: str, new: str) -> None:
    global t
    if old not in t:
        print("未找到:", old[:40])
        return
    t = t.replace(old, new, 1)


# 第 2 章：状态迁移图从 2.1 改为 2.3
rep("[[图:flow-state|图2.1 文章状态迁移与合法/非法路径]]",
    "[[图:flow-state|图2.3 文章状态迁移与合法/非法路径]]")
rep("合法与非法迁移必须分开验证，见图 2.1。", "合法与非法迁移必须分开验证，见图 2.3。")

# 第 6 章：按出现顺序 6.1–6.5
rep("[[图:chat-sample|图6.3 依文献确定样本量的对话记录]]",
    "[[图:chat-sample|图6.1 依文献确定样本量的对话记录]]")
rep("对话记录见图 6.3。", "对话记录见图 6.1。")
rep("[[图:chat-revise|图6.4 扩样后结论反转的对话记录]]",
    "[[图:chat-revise|图6.2 扩样后结论反转的对话记录]]")
rep("早期结论被推翻，见图 6.4。", "早期结论被推翻，见图 6.2。")
rep("[[图:llm-fidelity|图6.1 定位器保真度随样本与基准修正的变化]]",
    "[[图:llm-fidelity|图6.3 定位器保真度随样本与基准修正的变化]]")
rep("[[图:llm-runnable|图6.2 结构可运行率与严格可运行率对比]]",
    "[[图:llm-runnable|图6.4 结构可运行率与严格可运行率对比]]")

io.open(P, "w", encoding="utf-8", newline="\n").write(t)

import re
figs = [(m.group(1), m.group(2)) for m in
        re.finditer(r"\[\[图:[A-Za-z0-9\-]+\|图(\d+)\.(\d+)", t)]
print("图序列:", [f"{a}.{b}" for a, b in figs])
