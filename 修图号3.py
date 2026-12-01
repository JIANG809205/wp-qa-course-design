# -*- coding: utf-8 -*-
"""按图名重新赋值第 5、6 章图号，并修正正文引用。"""

import io
import re

P = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
t = io.open(P, encoding="utf-8").read()

# 图 key -> 期望编号
NUM = {
    "flow-state": "5.1",
    "cases-by-module": "5.2",
    "ev-mvn": "5.3",
    "ev-pytest": "5.4",
    "permission-matrix": "5.5",
    "ev-matrix": "5.6",
    "perf-tps": "5.7",
    "perf-p95": "5.8",
    "perf-cpu": "5.9",
    "perf-chain": "5.10",
    "fix-compare": "5.11",
    "defect-flow": "5.12",
    "compat-mobile": "5.13",
    "defects": "5.14",
    "chat-sample": "6.1",
    "chat-revise": "6.2",
    "llm-fidelity": "6.3",
    "llm-runnable": "6.4",
    "chat-metric": "6.5",
}


def fix_caption(m: re.Match) -> str:
    key, cap = m.group(1), m.group(2)
    num = NUM.get(key)
    if not num:
        return m.group(0)
    title = re.sub(r"^图\d+\.\d+\s*", "", cap)
    return f"[[图:{key}|图{num} {title}]]"


t = re.sub(r"\[\[图:([A-Za-z0-9\-]+)\|([^\]]+)\]\]", fix_caption, t)

# 正文引用
pairs = [
    ("合法与非法迁移必须分开验证，见图 \\d+\\.\\d+。", "合法与非法迁移必须分开验证，见图 5.1。"),
    ("结果见表 5\\.\\d+ 与图 \\d+\\.\\d+。", "结果见表 5.5 与图 5.2。"),
    ("执行结果见图 \\d+\\.\\d+；接口套件 26 条全部通过，见图 \\d+\\.\\d+。",
     "执行结果见图 5.3；接口套件 26 条全部通过，见图 5.4。"),
    ("结果见表 5\\.\\d+ 与图 \\d+\\.\\d+。", "结果见表 5.8 与图 5.5。"),
    ("压测链路与观测点见图 \\d+\\.\\d+。", "压测链路与观测点见图 5.10。"),
    ("修复前后对比见图 \\d+\\.\\d+，缺陷状态流转见图 \\d+\\.\\d+。",
     "修复前后对比见图 5.11，缺陷状态流转见图 5.12。"),
]
for pat, rep in pairs:
    t = re.sub(pat, rep, t, count=1)

io.open(P, "w", encoding="utf-8", newline="\n").write(t)

figs = [(m.group(1), m.group(2)) for m in
        re.finditer(r"\[\[图:[A-Za-z0-9\-]+\|图(\d+)\.(\d+)", t)]
print("图序列:", [f"{a}.{b}" for a, b in figs])
print("正文引用:", re.findall(r"见图\s*\d+\.\d+|图\s*\d+\.\d+", t)[:20])
