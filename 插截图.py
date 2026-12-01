# -*- coding: utf-8 -*-
"""清理渲染残留、统一文档标题，并把真实对话/文档截图插入报告。"""

from __future__ import annotations

import io
import re

# ---------- 1) 渲染器去掉 ** 与 --- ----------
p = r"E:\软件质量保证与测试课程设计\shots\截文档.py"
t = io.open(p, encoding="utf-8").read()
t = t.replace('        if s.startswith("|"):', '        if s == "---":\n            i += 1\n            continue\n        if s.startswith("|"):')
t = t.replace('out.append(f"<p>{html.escape(s)}</p>")',
              'out.append(f"<p>{html.escape(s.replace(chr(42)*2, \'\'))}</p>")')
t = t.replace('html.escape(m.group(2))', "html.escape(m.group(2).replace(chr(42)*2, ''))")
t = t.replace('html.escape(c)', "html.escape(c.replace(chr(42)*2, ''))")
t = t.replace('html.escape(lines[i].strip()[2:])', "html.escape(lines[i].strip()[2:].replace(chr(42)*2, ''))")
io.open(p, "w", encoding="utf-8", newline="\n").write(t)

# ---------- 2) 测试计划项目名统一 ----------
tp = r"E:\软件质量保证与测试课程设计\03-测试计划.md"
d = io.open(tp, encoding="utf-8").read()
d = d.replace("基于 DeepSeek 的开源 CMS 系统 Web 测试与质量评估——以 WordPress 为例",
              "基于大模型的开源 CMS 系统（WordPress）Web 测试")
io.open(tp, "w", encoding="utf-8", newline="\n").write(d)

# ---------- 3) 报告插入截图 ----------
mp = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
m = io.open(mp, encoding="utf-8").read()


def ins_after(anchor: str, block: str) -> None:
    global m
    i = m.find(anchor)
    if i < 0:
        print("锚点未找到:", anchor[:36])
        return
    j = m.find("\n\n", i)
    if j < 0:
        j = len(m)
    m = m[:j] + "\n\n" + block + m[j:]


ins_after("本次实践以本地 Docker 部署的 WordPress 7.1.5 为被测对象",
          "选题经过与模型的反复讨论，最终锁定开源 CMS 方向，对话记录见图 2.1。\n\n"
          "[[图:chat-topic|图2.1 选题论证的对话记录]]\n\n"
          "选题确定后先写测试计划，明确目标、范围、准入准出与进度，首页截图见图 2.2。\n\n"
          "[[图:doc-plan|图2.2 测试计划文档（节选）]]")

ins_after("评测统一 temperature=0.2、同一批输入",
          "样本量不是凭感觉定的。先查同类研究的样本规模与报告方式，再决定扩到多少，对话记录见图 6.3。\n\n"
          "[[图:chat-sample|图6.3 依文献确定样本量的对话记录]]\n\n"
          "样本从 3 条扩到 10 条后，模型排名发生反转，早期结论被推翻，见图 6.4。\n\n"
          "[[图:chat-revise|图6.4 扩样后结论反转的对话记录]]")

ins_after("三项发现值得记录。第一，\"格式对\"不等于\"能跑\"",
          "指标本身也经历过一次推翻：初版指标过松，三模型几乎全部 100%，自查后重写度量，见图 6.5。\n\n"
          "[[图:chat-metric|图6.5 指标过松的自查与修正对话]]")

io.open(mp, "w", encoding="utf-8", newline="\n").write(m)
print("图标记数:", m.count("[[图:"))
