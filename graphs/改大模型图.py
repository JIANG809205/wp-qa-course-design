# -*- coding: utf-8 -*-
"""把大模型介入点图改为三行，压到 6 英寸内。"""

import io

P = r"E:\软件质量保证与测试课程设计\graphs\生成graphviz.py"
t = io.open(P, encoding="utf-8").read()

start = t.index('FIGS["llm-workflow"] = r')
end = t.index("# 6. CI 流水线")
new = '''FIGS["llm-workflow"] = r\'\'\'digraph G {
  rankdir=TB;
\'\'\' + HEAD + r\'\'\'
  a1 [label="需求分析"];
  a2 [label="测试设计"];
  a3 [label="用例编写", fillcolor="#E8E8E8"];
  a4 [label="脚本实现", fillcolor="#E8E8E8"];
  a5 [label="环境数据", fillcolor="#E8E8E8"];
  b1 [label="测试执行"];
  b2 [label="失败分析", fillcolor="#E8E8E8"];
  b3 [label="缺陷报告", fillcolor="#E8E8E8"];
  b4 [label="回归测试"];
  b5 [label="总结", fillcolor="#E8E8E8"];

  {rank=same; a1; a2; a3;}
  {rank=same; a4; a5; b1;}
  {rank=same; b2; b3; b4;}
  a1 -> a2 -> a3;
  a3 -> a4;
  a4 -> a5 -> b1;
  b1 -> b2 -> b3 -> b4;
  b4 -> b5 [constraint=false];
  b5 [label="总结", fillcolor="#E8E8E8"];
} \'\'\'

'''
t = t[:start] + new + t[end:]
io.open(P, "w", encoding="utf-8", newline="\n").write(t)
print("已改为三行布局")
