# -*- coding: utf-8 -*-
"""目录去掉域，改为纯静态 H1–H3 条目（避免 LibreOffice 域底纹）。"""

import io

P = r"E:\软件质量保证与测试课程设计\生成报告docx-模板.py"
t = io.open(P, encoding="utf-8").read()

start = t.find("def add_toc(")
end = t.find("def build() -> None:")
new = '''def add_toc(doc: Document) -> None:
    """目录页：静态条目（H1–H3），右对齐点线 + 页码，外观与示例一致。"""
    import json as _json
    import os as _os

    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("目　　录")
    r.font.name = "Times New Roman"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    r.font.size = Pt(16)
    r.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)

    entries = []
    toc_path = _os.path.join(ROOT, "toc.json")
    if _os.path.exists(toc_path):
        entries = _json.load(open(toc_path, encoding="utf-8")).get("entries", [])

    for e in entries:
        lvl = int(e.get("level", 1))
        text = e.get("text", "")
        page = str(e.get("page", "—"))
        pp = doc.add_paragraph()
        pp.paragraph_format.first_line_indent = Cm(0)
        pp.paragraph_format.left_indent = Cm({1: 0, 2: 0.85, 3: 1.7}.get(lvl, 0))
        pp.paragraph_format.line_spacing = 1.3
        pp.paragraph_format.space_before = Pt(0)
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.tab_stops.add_tab_stop(Cm(14.6), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        rr = pp.add_run(text + "\\t" + page)
        rr.font.name = "Times New Roman"
        rr._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
        rr.font.size = Pt(12)
        rr.font.color.rgb = RGBColor(0, 0, 0)

    doc.add_page_break()


'''
t = t[:start] + new + t[end:]
io.open(P, "w", encoding="utf-8", newline="\n").write(t)
print("目录已改为静态条目")
