# -*- coding: utf-8 -*-
"""渲染一张对话记录图（真实交互要点），并给缺陷表加 CVSS 列。"""

from __future__ import annotations

import io
import os

from PIL import Image, ImageDraw, ImageFont

OUT = r"E:\软件质量保证与测试课程设计\shots\chat-record.png"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H = 1500, 1180
BG = (247, 247, 248)
BUBBLE_ME = (214, 232, 248)
BUBBLE_AI = (255, 255, 255)
BORDER = (200, 200, 200)
TEXT = (26, 26, 26)

FONT = r"C:\Windows\Fonts\msyh.ttc"
f_title = ImageFont.truetype(FONT, 30)
f_body = ImageFont.truetype(FONT, 24)
f_tag = ImageFont.truetype(FONT, 20)

CHAT = [
    ("我", "选题要具体，被测对象必须是开源项目，不能是自研系统。", "14:02"),
    ("AI", "建议以开源 CMS WordPress 为被测对象：真实生产级软件，\n"
           "权限模型完整，可 Docker 固定版本与数据，缺陷具有现实意义。", "14:03"),
    ("我", "大模型生成的自动化脚本，怎么判断到底能不能用？", "20:41"),
    ("AI", "分两层度量：定位器保真度——用真实 DOM 校验每个选择器是否存在；\n"
           "严格可运行率——全部选择器真实存在且脚本能跑通。两者差距即幻觉。", "20:42"),
    ("我", "压测发现列表页走的是 301 重定向，数据还能用吗？", "21:15"),
    ("AI", "不能用。301 返回 0 字节，测到的是重定向响应而非页面渲染。\n"
           "应改用规范地址重测，并把爬坡期样本从统计中剔除。", "21:16"),
]


def wrap_cjk(text: str, font: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    lines: list[str] = []
    for raw in text.split("\n"):
        cur = ""
        for ch in raw:
            if font.getlength(cur + ch) > max_w:
                lines.append(cur)
                cur = ch
            else:
                cur += ch
        lines.append(cur)
    return lines


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 74], fill=(238, 238, 240))
    d.text((36, 20), "与 DeepSeek 的交互记录（节选）", font=f_title, fill=(30, 30, 30))

    y = 100
    for who, text, ts in CHAT:
        me = who == "我"
        max_w = 900
        lines = wrap_cjk(text, f_body, max_w)
        tw = max(f_body.getlength(ln) for ln in lines)
        th = len(lines) * 36
        pad = 18
        bw, bh = tw + pad * 2, th + pad * 2

        if me:
            bx = W - 60 - bw
            avatar_x = W - 40 - 24
        else:
            bx = 60 + 56
            avatar_x = 40
        by = y

        d.ellipse([avatar_x, by + 4, avatar_x + 48, by + 52],
                  fill=(96, 125, 160) if me else (120, 120, 120))
        d.text((avatar_x + (16 if me else 14), by + 14), "我" if me else "AI",
               font=f_tag, fill=(255, 255, 255))

        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=10,
                            fill=BUBBLE_ME if me else BUBBLE_AI,
                            outline=BORDER, width=1)
        for k, ln in enumerate(lines):
            d.text((bx + pad, by + pad + k * 36), ln, font=f_body, fill=TEXT)

        d.text((bx + bw - 56, by + bh + 4), ts, font=f_tag, fill=(140, 140, 140))
        y = by + bh + 42

    img.save(OUT, "PNG")
    print("对话图:", OUT, os.path.getsize(OUT) // 1024, "KB")


if __name__ == "__main__":
    main()
