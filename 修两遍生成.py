# -*- coding: utf-8 -*-
"""修正两遍生成：读精简稿、写临时文件再替换，避免 Word 占用失败。"""

import io

P = r"E:\软件质量保证与测试课程设计\生成带目录报告.py"
t = io.open(P, encoding="utf-8").read()

t = t.replace('MD = os.path.join(ROOT, "报告-按示例模板.md")',
              'MD = os.path.join(ROOT, "报告-精简版.md")')

# 目标路径改为临时文件，最后替换
t = t.replace('DOCX = os.path.join(ROOT, "课程设计报告-241303109-蒋晓涵.docx")',
              'DOCX = os.path.join(ROOT, "课程设计报告-241303109-蒋晓涵.docx")\n'
              'BUILD = os.path.join(ROOT, "_build_report.docx")')
t = t.replace('env = dict(os.environ, OUT_DOCX=DOCX, PYTHONIOENCODING="utf-8")',
              'env = dict(os.environ, OUT_DOCX=BUILD, PYTHONIOENCODING="utf-8")')
t = t.replace('subprocess.run([NODE, CLI, "convert", "--input", DOCX, "--output", pdf_path],',
              'subprocess.run([NODE, CLI, "convert", "--input", BUILD, "--output", pdf_path],')

# 末尾替换
tail = '''
    # 用生成结果替换正式文件（被占用时保留 _build_report.docx）
    import shutil
    try:
        shutil.move(BUILD, DOCX)
        print("已替换正式文件:", os.path.basename(DOCX))
    except Exception as e:  # noqa: BLE001
        print("⚠ 无法替换（文件可能被 Word 打开）:", e)
        print("   新文件已生成:", BUILD)
'''
if "已替换正式文件" not in t:
    marker = '''    for f in (pdf1, pdf2):
        try:
            os.remove(f)
        except OSError:
            pass'''
    t = t.replace(marker, marker + "\n" + tail)
    io.open(P, "w", encoding="utf-8", newline="\n").write(t)
    print("已修正：MD 指向精简稿、改为临时文件替换")
else:
    print("已存在替换逻辑")
