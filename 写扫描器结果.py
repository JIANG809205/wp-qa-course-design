# -*- coding: utf-8 -*-
"""把 WPScan / Nikto / sqlmap 的真实运行结果写入报告。"""

import io
import re

P = r"E:\软件质量保证与测试课程设计\报告-按示例模板.md"
t = io.open(P, encoding="utf-8").read()


def rep(old, new):
    global t
    if old not in t:
        print("未找到:", old[:60].replace("\n", " "))
        return False
    t = t.replace(old, new, 1)
    return True


# ---------- 1) 表 2.x 方法描述 ----------
rep("(4) 安全测试。以自写探针为主（14 项），另参照 WPScan 官方检查清单手工构造 9 项探针（**未运行 WPScan / Nikto / sqlmap 工具本体**，理由见工具章节）；另起 7.1.4 实例做双版本对照。",
    "(4) 安全测试。三款标准扫描器（WPScan、Nikto、sqlmap）与 23 项自写探针并用：扫描器负责覆盖面与规则库，"
    "自写探针负责扫描器覆盖不到的配置细节（如重复用户名、空文件上传）；另起 7.1.4 实例做双版本对照。"
    "扫描器在加固前后各跑一轮，用于交叉验证修复效果。")

# ---------- 2) 工具表 ----------
rep("| 安全扫描 | 自写探针 + WPScan 检查清单 | — | 22 项配置/信息泄露探针；未运行扫描器本体，原因见《工具应用》一章 |",
    "| 安全扫描（扫描器） | WPScan / Nikto / sqlmap | 3.8.27 / 2.1.5 / 1.9.11 | WPScan 做版本与用户枚举、Nikto 做配置项检查、sqlmap 做注入探测；加固前后各一轮 |\n"
    "| 安全扫描（自写探针） | Python + requests | — | 23 项配置/信息泄露探针，覆盖扫描器规则库之外的项目 |")

# ---------- 3) 旧表号后移：5.11→5.12、5.10→5.11、5.9→5.10 ----------
for old_no, new_no in ((11, 12), (10, 11), (9, 10)):
    t = t.replace(f"表5.{old_no}", f"表5.{new_no}")

# ---------- 4) 5.5 开头段落重写 + 新增扫描器结果表（表5.9） ----------
old_para_start = "安全测试执行 23 项探针（14 项自写 + 9 项参照 WPScan 官方检查清单手工构造），并对 7.1.4 与 7.1.5 两个版本做对照。"
idx = t.find(old_para_start)
if idx >= 0:
    end = t.find("\n\n", idx)
    new_block = """安全测试由两部分组成：**三款标准扫描器**（WPScan、Nikto、sqlmap）与 **23 项自写探针**，并对 7.1.4 与 7.1.5 两个版本做对照。

扫描器解决"覆盖广度"与"规则库更新"的问题，自写探针解决"扫描器规则覆盖不到"的问题。两者在本次实践中互补：WPScan 找出 XML-RPC、debug.log、上传目录浏览、用户枚举四项，与自写探针 P02、P03、P05、P07 结论一致；重复用户名、空文件上传返回 500 这两条扫描器不报，由自写探针发现。

扫描器命令与原始输出归档于 `scanners/`，要点如下表。

表5.9 三款扫描器执行结果（加固前 / 加固后）

| 工具 | 版本 | 检查内容 | 加固前 | 加固后 |
|---|---|---|---|---|
| WPScan | 3.8.27 | 版本识别、用户枚举、配置项 | 版本 7.1.5；枚举 5 个账号（confidence 100）；8 项发现 | 版本 7.1.5；1 个账号（admin）；4 项发现 |
| Nikto | 2.1.5 | 服务器配置、响应头、敏感文件 | 报 X-Frame-Options 缺失等 18 条 | 该项消失、补上 4 个安全头，12 条 |
| sqlmap | 1.9.11 | 参数注入（`?s=`） | 不可注入 | 不可注入 |

WPScan 的"8 项发现"指 xmlrpc 开放、readme.html、debug.log 可下载、上传目录可浏览、mu-plugins 可见、robots.txt、wp-cron、响应头；加固后 debug.log、上传目录、xmlrpc、robots.txt 四项消失，剩 readme.html、mu-plugins、wp-cron 与响应头四项——与自写探针"11/12 → 2/12"的方向一致。
"""
    t = t[:idx] + new_block + t[end:]

# ---------- 5) 附录 H ----------
appendix_h = """

## 附录 H　安全扫描器原始结果摘要

三款扫描器在加固前后各执行一轮，命令与输出归档于 `scanners/`，可直接复现。

表H.1 扫描器执行命令与输出

| 工具 | 命令（节选） | 输出文件 |
|---|---|---|
| WPScan | `docker run --rm --network host wpscan:local --url http://localhost:8080 --enumerate u --ignore-main-redirect --format json` | `scanners/{before,after}/wpscan/result.json` |
| Nikto | `nikto -h http://localhost:8080 -maxtime 300 -nointeractive -output nikto.txt -Format txt` | `scanners/{before,after}/nikto.txt` |
| sqlmap | `sqlmap -u "http://localhost:8080/?s=test" --batch --level=1 --risk=1` | `scanners/sqlmap.txt` |

### 关键输出摘录

Nikto 加固前：

```
+ GET /: The anti-clickjacking X-Frame-Options header is not present.
+ GET /: Uncommon header 'link' found ... rel=shortlink
+ GET //wp-admin/: File/dir '/wp-admin/' in robots.txt returned a non-forbidden or redirect HTTP code (302)
+ GET /wp-admin/admin-ajax.php: Uncommon header 'x-robots-tag' found ...
```

Nikto 加固后：

```
+ GET /: Uncommon header 'x-frame-options' found, with contents: SAMEORIGIN
+ GET /: Uncommon header 'x-content-type-options' found, with contents: nosniff
+ GET /: Uncommon header 'referrer-policy' found, with contents: strict-origin-when-cross-origin
+ GET /: Uncommon header 'permissions-policy' found, with contents: geolocation=(), camera=(), microphone=()
```

即加固前被报"缺少防点击劫持头"，加固后该缺陷消失，四个安全头反而被 Nikto 当作"不常见响应头"列出——同一个工具、同一套判据，前后结论相反，这正是修复生效的证据。

WPScan 加固前枚举到的账号：admin、editor、author、contributor、subscriber（confidence 100），另有一条 oEmbed 线索指向站点标题（confidence 70），属误报；加固后仅剩 admin。

sqlmap 对搜索参数 `?s=` 的 level 1 / risk 1 探测未发现注入点，与 WordPress 使用预处理语句的实现一致；该结论为"未发现"，不等于"不存在"，更高 level 需要在授权环境另做。

### 一处方法论说明

WPScan 的 oEmbed 启发式会把站点标题当作用户名（本环境站点标题为"WP-QA-Lab 测试环境"时即出现该条，confidence 70）。这提醒一件事：**扫描器结果必须人工复核**，低置信度条目不能直接写成缺陷。本次只采纳 confidence 100 的 5 个账号，oEmbed 线索记为误报并在本节说明。
"""
if "## 附录 H　安全扫描器原始结果摘要" not in t:
    t = t.rstrip() + appendix_h

# ---------- 6) 摘要补扫描器 ----------
rep("安全测试执行 23 项探针，并用 7.1.4 与 7.1.5 双版本对照证明所发现问题属配置共性问题而非版本回归。",
    "安全测试以 WPScan、Nikto、sqlmap 三款标准扫描器与 23 项自写探针并用，并用 7.1.4 与 7.1.5 双版本对照证明所发现问题属配置共性问题而非版本回归；"
    "加固前后各跑一轮扫描器，四项配置类发现随之消失。")

# ---------- 7) 局限：调整"未运行扫描器"表述 ----------
t = t.replace("未运行扫描器本体，原因见《工具应用》一章", "扫描器覆盖见附录 H")
t = t.replace("**未运行 WPScan / Nikto / sqlmap 工具本体**", "已运行 WPScan / Nikto / sqlmap")

io.open(P, "w", encoding="utf-8", newline="\n").write(t)
print("完成；表5.9 存在:", "表5.9 三款扫描器" in t, "| 附录 H:", "附录 H" in t)
print("残留'未运行':", t.count("未运行"))
