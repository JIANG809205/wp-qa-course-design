# -*- coding: utf-8 -*-
"""尝试用无头 Chrome 截取 DSH GUI 的对话页面。"""

from __future__ import annotations

import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

URL = "http://127.0.0.1:54791"
OUT = r"E:\软件质量保证与测试课程设计\shots"
os.makedirs(OUT, exist_ok=True)

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1440,2200")
opts.add_argument("--hide-scrollbars")
opts.add_argument("--force-device-scale-factor=2")
opts.add_argument("--no-sandbox")
opts.add_argument("--disable-gpu")

drv = webdriver.Chrome(options=opts)
try:
    drv.get(URL)
    time.sleep(8)
    title = drv.title
    body = drv.find_element("tag name", "body").text[:300]
    path = os.path.join(OUT, "gui-root.png")
    drv.save_screenshot(path)
    print("标题:", title)
    print("正文前 300 字:", body.replace("\n", " | ")[:300])
    print("截图:", path, os.path.getsize(path) // 1024, "KB")
finally:
    drv.quit()
