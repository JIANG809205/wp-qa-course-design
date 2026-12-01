# -*- coding: utf-8 -*-
"""第 5 章图号统一：状态迁移图作 5.1，其余顺移；同步正文引用。"""

import io
import re

P = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
t = io.open(P, encoding="utf-8").read()

# 从大到小顺移，避免撞号
for n in range(13, 0, -1):
    t = t.replace(f"图5.{n}", f"图5.{n + 1}")

# 状态迁移图：2.3 -> 5.1
t = t.replace("[[图:flow-state|图2.3 文章状态迁移与合法/非法路径]]",
              "[[图:flow-state|图5.1 文章状态迁移与合法/非法路径]]")
t = t.replace("合法与非法迁移必须分开验证，见图 2.3。",
              "合法与非法迁移必须分开验证，见图 5.1。")

io.open(P, "w", encoding="utf-8", newline="\n").write(t)

figs = [(m.group(1), m.group(2)) for m in
        re.finditer(r"\[\[图:[A-Za-z0-9\-]+\|图(\d+)\.(\d+)", t)]
print("图序列:", [f"{a}.{b}" for a, b in figs])
refs = re.findall(r"见图\s*(\d+\.\d+)", t)
print("正文引用:", refs)
