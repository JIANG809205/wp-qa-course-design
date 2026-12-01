# -*- coding: utf-8 -*-
"""按示例版式改造：标题编号、摘要独占一页、三线表、封面常量对齐。"""

from __future__ import annotations

import io
import re

GEN = r"E:\软件质量保证与测试课程设计\生成报告docx-模板.py"
t = io.open(GEN, encoding="utf-8").read()

# ---------- 1) 封面常量：团队仅本人、班级无空格 ----------
t = re.sub(r"TEAM_ROWS = \[.*?\]",
           'TEAM_ROWS = [\n    ("蒋晓涵", "选题论证、环境搭建、用例设计与执行、大模型评测、报告撰写"),\n]',
           t, flags=re.S)
t = t.replace('"班级": "软件 2401"', '"班级": "软件2401"')
t = t.replace('"班级": "软件2401"', '"班级": "软件2401"')

# ---------- 2) 三线表 ----------
old_style = '''    tb = doc.add_table(rows=len(rows), cols=ncol)
    tb.style = "Table Grid"'''
new_style = '''    tb = doc.add_table(rows=len(rows), cols=ncol)
    _three_line(tb)'''
if old_style in t:
    t = t.replace(old_style, new_style, 1)

helper = '''
def _three_line(tb) -> None:
    """三线表：顶线、表头下线、底线，无竖线。"""
    tblPr = tb._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge, val, sz in (("top", "single", "12"), ("bottom", "single", "12"),
                          ("left", "none", "0"), ("right", "none", "0"),
                          ("insideH", "none", "0"), ("insideV", "none", "0")):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), sz)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tblPr.append(borders)

    for cell in tb.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcB = OxmlElement("w:tcBorders")
        bot = OxmlElement("w:bottom")
        bot.set(qn("w:val"), "single")
        bot.set(qn("w:sz"), "6")
        bot.set(qn("w:space"), "0")
        bot.set(qn("w:color"), "000000")
        tcB.append(bot)
        tcPr.append(tcB)


'''
if "_three_line" not in t.split("def add_table")[0]:
    t = t.replace("def add_table(", helper + "def add_table(", 1)

# ---------- 3) 摘要独占一页；目的与要求另起一页 ----------
old_loop = '''        m = re.match(r"^(#{1,4})\\s+(.*)$", s)'''
new_loop = '''        if s in ("# 摘要", "# 目的与要求"):
            doc.add_page_break()
        m = re.match(r"^(#{1,4})\\s+(.*)$", s)'''
if old_loop in t and 'if s in ("# 摘要", "# 目的与要求")' not in t:
    t = t.replace(old_loop, new_loop, 1)

io.open(GEN, "w", encoding="utf-8", newline="\n").write(t)
print("生成器已改：团队行、班级、三线表、摘要分页")
