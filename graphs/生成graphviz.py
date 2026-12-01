# -*- coding: utf-8 -*-
"""Graphviz 图：紧凑两行布局，控制物理宽度 ≤ 6.5 英寸，黑白灰风格。"""

from __future__ import annotations

import os
import re
import subprocess

OUT = r"E:\软件质量保证与测试课程设计\graphs"
DOT = r"C:\Program Files\Graphviz\bin\dot.exe"
os.makedirs(OUT, exist_ok=True)

HEAD = r'''
  graph [fontname="Microsoft YaHei", fontsize=9, bgcolor="white",
         pad="0.08", nodesep="0.20", ranksep="0.28", splines=polyline];
  node  [shape=box, style="rounded,filled", fillcolor="white",
         color="#555555", penwidth=0.9, fontname="Microsoft YaHei",
         fontsize=9, fontcolor="#1A1A1A", margin="0.10,0.05", height=0.34];
  edge  [color="#555555", penwidth=0.8, arrowsize=0.5,
         fontname="Microsoft YaHei", fontsize=8, fontcolor="#333333"];
'''

FIGS: dict[str, str] = {}

# 1. 总体流程（两行）
FIGS["flow-test"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
  n1 [label="需求分析"];
  n2 [label="测试计划"];
  n3 [label="用例设计"];
  n5 [label="测试执行"];
  n6 [label="缺陷管理"];
  n7 [label="评估与报告", fillcolor="#F2F2F2"];
  n4 [label="环境准备"];

  {rank=same; n1; n2; n3;}
  {rank=same; n5; n6; n7;}
  n1 -> n2 -> n3;
  n3 -> n4;
  n4 -> n5;
  n5 -> n6 -> n7;
  fix [label="配置加固", style="rounded,dashed,filled"];
  rt  [label="回归复测", fillcolor="#F2F2F2"];
  n6 -> fix;
  fix -> rt;
  rt -> n5 [constraint=false];
}'''

# 2. 状态迁移（两行）
FIGS["flow-state"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
  draft   [label="草稿"];
  pending [label="待审"];
  publish [label="已发布"];
  trash   [label="回收站"];
  del     [label="永久删除", style="rounded,dashed,filled"];

  {rank=same; draft; pending; publish;}
  {rank=same; del; trash;}

  draft -> pending [label="提交"];
  pending -> publish [label="通过"];
  publish -> trash [label="回收"];
  trash -> publish [label="还原", style="dashed", constraint=false];
  trash -> del [label="删除", style="dashed"];
  pending -> publish [label="越权发布", style="dashed", constraint=false, fontcolor="#8B1A1A"];
  draft -> publish [label="跳步", style="dashed", constraint=false, fontcolor="#8B1A1A"];
}'''

# 3. 缺陷生命周期（两行）
FIGS["defect-flow"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
  d1 [label="发现"];
  d2 [label="登记"];
  d3 [label="定级"];
  d4 [label="修复"];
  d5 [label="复测"];
  d6 [label="关闭/遗留", fillcolor="#F2F2F2"];

  {rank=same; d1; d2; d3;}
  {rank=same; d4; d5; d6;}

  d1 -> d2 -> d3;
  d3 -> d4;
  d4 -> d5 -> d6;
  dup [label="撤销/降级", style="rounded,dashed,filled"];
  d3 -> dup [style=dashed];
  dup -> d2 [style=dashed, constraint=false];
}'''

# 4. 环境拓扑
FIGS["env-topology"] = r'''digraph G {
  rankdir=TB;
  compound=true;
''' + HEAD + r'''
  subgraph cluster_host {
    label="Windows 11 宿主机（8 核 / 16 GB）";
    fontsize=9; fontcolor="#333333"; color="#888888"; style="rounded"; penwidth=0.9;
    subgraph cluster_wsl {
      label="WSL2 Ubuntu 22.04 · Docker 29.1.3 · Compose 2.40.3";
      fontsize=8; fontcolor="#555555"; color="#999999"; style="rounded,dashed"; penwidth=0.8;
      vol   [label="数据卷 wp_data"];
      net   [label="网络 wp-test"];
      app   [label="wp-app\nApache 2.4.52 + PHP 8.1.2\nWordPress 7.1.5 · :8080", fillcolor="#F2F2F2"];
      db    [label="wp-db\nMariaDB 10.6"];
      redis [label="wp-redis\nRedis 7（未启用）", style="rounded,filled,dashed"];
    }
    subgraph cluster_tools {
      label="测试客户端";
      fontsize=8; fontcolor="#555555"; color="#999999"; style="rounded"; penwidth=0.8;
      jm [label="JMeter 5.6.3"];
      se [label="Selenium + TestNG"];
      pt [label="pytest"];
      pb [label="安全探针"];
    }
  }

  {rank=same; vol; app; redis;}
  {rank=same; net; db;}
  {rank=same; jm; se; pt; pb;}

  vol -> app [label="挂载"];
  net -> db;
  app -> db [label="SQL"];
  db -> redis [label="缓存", style=dashed];
  jm -> app; se -> app; pt -> app; pb -> app;
}'''

# 5. 大模型介入点（两行）
FIGS["llm-workflow"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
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
  b4 -> b5;
}'''

# 6. CI 流水线
FIGS["ci-pipeline"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
  push [label="push / PR"];
  j1 [label="job1 静态检查"];
  j2 [label="job2 端到端冒烟"];
  j3 [label="job3 评测自检", fillcolor="#F2F2F2"];
  end [label="结果", fillcolor="#F2F2F2"];
  {rank=same; j1; j2;}
  push -> j1; push -> j2; j1 -> j3; j2 -> j3; j3 -> end;
}'''

# 7. 压测链路
FIGS["perf-chain"] = r'''digraph G {
  rankdir=TB;
''' + HEAD + r'''
  jm  [label="JMeter\n10/50/100 线程"];
  ap  [label="Apache 2.4.52"];
  wp  [label="WordPress 7.1.5", fillcolor="#F2F2F2"];
  db  [label="MariaDB 10.6"];
  jtl [label="jtl 原始记录"];
  cpu [label="docker stats"];
  {rank=same; jm; jtl;}
  {rank=same; ap; cpu;}
  {rank=same; wp; db;}
  jm -> ap [label="HTTP"];
  ap -> wp;
  wp -> db [label="SQL"];
  jm -> jtl [style=dashed];
  cpu -> ap [style=dashed];
}'''

rows = [
    ("P01 安全响应头", "缺失 4 项", "0 项"),
    ("P02 debug.log", "200", "403"),
    ("P03 目录索引", "200", "403"),
    ("P04 readme.html", "200", "200 遗留"),
    ("P05 XML-RPC", "200", "403"),
    ("P06 作者枚举", "301", "404"),
    ("P07 REST 用户", "200", "404"),
    ("P08 空文件上传", "500", "400"),
    ("P09 重名用户", "500", "400"),
    ("P10 登录限流", "无限制", "429"),
    ("P11 非法参数", "400", "400"),
    ("P12 license.txt", "200", "200 遗留"),
]
cells = "".join(
    f'<TR><TD ALIGN="LEFT">{n}</TD><TD>{b}</TD><TD>{a}</TD></TR>' for n, b, a in rows
)
FIGS["fix-compare"] = f'''digraph G {{
  node [shape=plaintext, fontname="Microsoft YaHei", fontsize=9];
  tbl [label=<
    <TABLE BORDER="0" CELLBORDER="0.8" CELLSPACING="0" CELLPADDING="5" COLOR="#777777">
      <TR><TD><B>探针</B></TD><TD><B>加固前</B></TD><TD><B>加固后</B></TD></TR>
      {cells}
    </TABLE>>];
}}'''


def measure(dot_path: str) -> tuple[float, float]:
    r = subprocess.run([DOT, "-Tplain", dot_path], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    m = re.match(r"graph\s+[\d.]+\s+([\d.]+)\s+([\d.]+)", r.stdout)
    return (float(m.group(1)), float(m.group(2))) if m else (0, 0)


def main() -> None:
    for name, src in FIGS.items():
        dot_path = os.path.join(OUT, f"{name}.dot")
        png_path = os.path.join(OUT, f"{name}.png")
        with open(dot_path, "w", encoding="utf-8") as f:
            f.write(src)
        w, h = measure(dot_path)
        subprocess.run([DOT, "-Tpng", "-Gdpi=200", dot_path, "-o", png_path],
                       capture_output=True)
        flag = "" if w <= 6.6 else "  ← 偏宽"
        print(f"{name:<14} {w:5.2f} x {h:5.2f} in{flag}")


if __name__ == "__main__":
    main()
