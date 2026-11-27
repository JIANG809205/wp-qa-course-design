# -*- coding: utf-8 -*-
"""把扫描器结果表移到探针表之后，保持表号顺序。"""

import io

P = r"E:\软件质量保证与测试课程设计\报告-按示例模板.md"
t = io.open(P, encoding="utf-8").read()

start_marker = "扫描器命令与原始输出归档于 `scanners/`，要点如下表。"
end_marker = "与自写探针\"11/12 → 2/12\"的方向一致。"

i = t.find(start_marker)
j = t.find(end_marker)
if i < 0 or j < 0:
    raise SystemExit(f"定位失败: {i}, {j}")

block = t[i:j + len(end_marker)]
t = t[:i] + t[j + len(end_marker):]
# 清理多余空行
t = t.replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")

# 插入到探针表之后（表5.8 表格结束、'为判断问题是否为版本回归' 之前）
anchor = "为判断问题是否为版本回归，另起 WordPress 7.1.4 实例（8082）"
k = t.find(anchor)
if k < 0:
    raise SystemExit("插入锚点未找到")

t = t[:k] + block + "\n\n" + t[k:]

io.open(P, "w", encoding="utf-8", newline="\n").write(t)
print("已移动扫描器表；表5.8 在表5.9 之前:", t.find("表5.8 安全探针") < t.find("表5.9 三款扫描器"))
