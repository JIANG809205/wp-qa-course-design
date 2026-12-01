# -*- coding: utf-8 -*-
"""报告图映射切换到 Graphviz 版本，并按物理尺寸设定插入宽度。"""

import io
import re

P = r"E:\软件质量保证与测试课程设计\生成报告docx-模板.py"
t = io.open(P, encoding="utf-8").read()

# 1) 替换图路径
for key in ("flow-test", "flow-state", "defect-flow", "env-topology",
            "llm-workflow", "ci-pipeline", "perf-chain", "fix-compare"):
    t = t.replace(f'"{key}": "diagrams/{key}.png",', f'"{key}": "graphs/{key}.png",')
    t = t.replace(f'"{key}": "wp-perf/charts-final/{key}.png",', f'"{key}": "graphs/{key}.png",')

# 2) 插入宽度：按 Graphviz 物理尺寸 1:1
widths = {
    "flow-test": 11.8, "flow-state": 11.5, "defect-flow": 11.5,
    "env-topology": 14.4, "llm-workflow": 15.2, "ci-pipeline": 8.2,
    "perf-chain": 9.0, "fix-compare": 7.2,
}
m = re.search(r"override = \{(.*?)\}", t, re.S)
if m:
    body = m.group(1)
    for k, v in widths.items():
        if f'"{k}"' in body:
            body = re.sub(rf'"{k}": [\d.]+', f'"{k}": {v}', body)
        else:
            body = body.rstrip().rstrip(",") + f',\n            "{k}": {v}'
    t = t[:m.start()] + "override = {" + body + "}" + t[m.end():]
    io.open(P, "w", encoding="utf-8", newline="\n").write(t)
    print("图映射与宽度已更新")
else:
    print("未找到 override")
print("graphs/ 引用数:", t.count('"graphs/'))
