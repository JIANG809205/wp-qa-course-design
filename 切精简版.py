# -*- coding: utf-8 -*-
"""切换到精简版报告；目录改为示例同款（TOC 域 + 预置 H1–H3 条目）；标题英文用 Times New Roman。"""

import io

GEN = r"E:\软件质量保证与测试课程设计\生成报告docx-模板.py"
TOCGEN = r"E:\软件质量保证与测试课程设计\生成带目录报告.py"

t = io.open(GEN, encoding="utf-8").read()

# 1) 源文件切换
t = t.replace('SRC = os.path.join(ROOT, "报告-按示例模板.md")',
              'SRC = os.path.join(ROOT, "报告-精简版.md")')

# 2) 目录：TOC 域 + 预置条目（H1–H3），点线右对齐
start = t.find("def add_toc(")
end = t.find("def build() -> None:")
if start < 0 or end < 0:
    raise SystemExit("找不到 add_toc")

new_toc = '''def add_toc(doc: Document) -> None:
    """目录页：TOC 域，预置 H1–H3 条目与页码（Word 中按 F9 可刷新）。"""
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

    # 域开始
    p0 = doc.add_paragraph()
    p0.paragraph_format.first_line_indent = Cm(0)
    r0 = p0.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve")
    it.text = ' TOC \\\\o "1-3" \\\\h \\\\z \\\\u '
    sep = OxmlElement("w:fldChar"); sep.set(qn("w:fldCharType"), "separate")
    for e in (b, it, sep):
        r0._r.append(e)

    # 域结果：预置条目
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

    # 域结束
    pz = doc.add_paragraph()
    pz.paragraph_format.first_line_indent = Cm(0)
    rz = pz.add_run()
    fe = OxmlElement("w:fldChar"); fe.set(qn("w:fldCharType"), "end")
    rz._r.append(fe)

    doc.add_page_break()


'''
t = t[:start] + new_toc + t[end:]

# 3) 标题英文用 Times New Roman（中文仍黑体）
t = t.replace('''        r = p.add_run(text)
        r.font.name = "黑体"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        r.font.size = Pt(18)''',
              '''        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        r.font.size = Pt(18)''')
t = t.replace('''        r = p.add_run(text)
        r.font.name = "黑体"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        r.font.size = Pt({1: 14, 2: 12, 3: 12}[min(level, 3)])''',
              '''        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        r.font.size = Pt({1: 14, 2: 12, 3: 12}[min(level, 3)])''')

io.open(GEN, "w", encoding="utf-8", newline="\n").write(t)
print("生成器已更新：SRC 切换 / TOC 域 / 标题字体")

# 4) 两遍定位扩展到 H1–H3
g = io.open(TOCGEN, encoding="utf-8").read()
g = g.replace('m = re.match(r"^(#{1,2})\\s+(.*)$", s)', 'm = re.match(r"^(#{1,3})\\s+(.*)$", s)')
g = g.replace('m = re.match(r"^(#{1,2})\\s+(.*)$", ln.strip())', 'm = re.match(r"^(#{1,3})\\s+(.*)$", ln.strip())')
io.open(TOCGEN, "w", encoding="utf-8", newline="\n").write(g)
print("两遍脚本已扩展到 H1–H3")
