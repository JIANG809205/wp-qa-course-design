# -*- coding: utf-8 -*-
"""解析示例报告：标题结构、样式、目录、图表与截图数量。"""

from __future__ import annotations

import collections
import re

from docx import Document

P = r"E:\软件质量保证与测试课程设计\（示例）课程设计报告-学号-姓名.docx"
d = Document(P)

print("=== 段落样式分布 ===")
print(dict(collections.Counter(p.style.name for p in d.paragraphs)))

print("\n=== 目录相关 ===")
xml = d.element.xml
print("含 TOC 域:", "TOC \\" in xml)
for i, p in enumerate(d.paragraphs[:14]):
    print(f"  [{i}] style={p.style.name!r} text={p.text.strip()[:70]!r}")

print("\n=== 标题结构（前 60 个）===")
n = 0
for p in d.paragraphs:
    t = p.text.strip()
    if not t:
        continue
    st = p.style.name
    if st.startswith("Heading") or (p.runs and p.runs[0].bold and len(t) < 40 and st == "Normal"):
        size = max((r.font.size.pt for r in p.runs if r.font.size), default=0)
        print(f"  {st:<10} {size:>4}pt | {t[:60]}")
        n += 1
        if n >= 60:
            break

print("\n=== 统计 ===")
print("段落", len(d.paragraphs), "表格", len(d.tables), "图片", len(d.inline_shapes))
