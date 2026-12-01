# -*- coding: utf-8 -*-
"""把工作区 Markdown 文档渲染成页面截图（HTML + 无头 Chrome）。"""

from __future__ import annotations

import html
import os
import re
import subprocess

ROOT = r"E:\软件质量保证与测试课程设计"
OUT = os.path.join(ROOT, "shots")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CSS = """
@page { size: 900px 1200px; margin: 0; }
body { width: 900px; margin: 0; padding: 44px 52px; background: #fff;
       font-family: "Microsoft YaHei", sans-serif; color: #1a1a1a; }
h1 { font-size: 22px; margin: 0 0 6px 0; font-weight: 700; }
h2 { font-size: 15px; margin: 18px 0 6px 0; font-weight: 700; }
h3 { font-size: 13px; margin: 12px 0 4px 0; font-weight: 700; }
p  { font-size: 12px; line-height: 1.9; margin: 5px 0; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; }
th, td { border: 1px solid #999; padding: 4px 6px; font-size: 11px; }
th { background: #f2f2f2; }
.meta { font-size: 10px; color: #666; border-bottom: 1px solid #ccc;
        padding-bottom: 6px; margin-bottom: 12px; }
"""


def md_to_html(md: str) -> str:
    out: list[str] = []
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s == "---":
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = []
            for ln in block:
                cells = [c.strip() for c in ln.strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    continue
                rows.append(cells)
            if rows:
                out.append("<table>")
                for r_i, row in enumerate(rows):
                    tag = "th" if r_i == 0 else "td"
                    out.append("<tr>" + "".join(
                        f"<{tag}>{html.escape(c.replace(chr(42)*2, ''))}</{tag}>" for c in row) + "</tr>")
                out.append("</table>")
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{html.escape(m.group(2).replace(chr(42)*2, ''))}</h{lvl}>")
            i += 1
            continue
        if s.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(html.escape(lines[i].strip()[2:].replace(chr(42)*2, '')))
                i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
            continue
        out.append(f"<p>{html.escape(s.replace(chr(42)*2, ''))}</p>")
        i += 1
    return "\n".join(out)


def shoot(md_name: str, png_name: str, title: str) -> None:
    md = open(os.path.join(ROOT, md_name), encoding="utf-8").read()
    body = md_to_html(md)
    doc = f"""<!doctype html><html><head><meta charset="utf-8">
<style>{CSS}</style></head><body>
<div class="meta">工作区文档 · {html.escape(md_name)}</div>
{body}
</body></html>"""
    html_path = os.path.join(OUT, png_name.replace(".png", ".html"))
    open(html_path, "w", encoding="utf-8").write(doc)
    png_path = os.path.join(OUT, png_name)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=900,1200", "--virtual-time-budget=3000",
                    f"--screenshot={png_path}", f"file:///{html_path.replace(chr(92), '/')}"],
                   capture_output=True, timeout=90)
    print(png_name, "OK" if os.path.exists(png_path) else "FAIL",
          os.path.getsize(png_path) // 1024 if os.path.exists(png_path) else 0, "KB")


if __name__ == "__main__":
    shoot("03-测试计划.md", "doc-plan.png", "测试计划")
    shoot("02-选题终审.md", "doc-topic.png", "选题终审")
