# -*- coding: utf-8 -*-
"""同步更新核验文档与 README（扫描器已实际运行）。"""

import io

V = r"E:\软件质量保证与测试课程设计\标准符合性核验报告.md"
R = r"E:\软件质量保证与测试课程设计\README.md"

t = io.open(V, encoding="utf-8").read()
t = t.replace("| 安全性测试 | 是 | 23 项探针 + 双版本对照 + 加固复测 | 未做渗透式攻击链验证 |",
              "| 安全性测试 | 是 | WPScan / Nikto / sqlmap 三款扫描器 + 23 项探针 + 双版本对照 + 加固复测 | 未做渗透式攻击链验证 |")
t = t.replace("| 配置探针、双版本对照、响应头检查 |", "| 三款扫描器 + 自写探针 + 双版本对照 |")
if "扫描器实际运行" not in t:
    t = t.rstrip() + """

---

## 十一、扫描器补测（本轮新增）

此前因环境离线，报告声明"未运行扫描器本体"。本轮网络可达，已安装并实际运行三款标准扫描器，加固前后各一轮：

| 工具 | 版本 | 加固前 | 加固后 |
|---|---|---|---|
| WPScan | 3.8.27 | 版本 7.1.5，枚举 5 个账号（confidence 100），8 项发现 | 1 个账号，4 项发现 |
| Nikto | 2.1.5 | 18 条，含 "X-Frame-Options header is not present" | 12 条，该缺陷消失，四个安全头被列为 uncommon header |
| sqlmap | 1.9.11 | `?s=` 参数不可注入 | 同 |

与自写探针的结论一致：debug.log、上传目录、XML-RPC、用户枚举四项在加固后消失，对应"11/12 → 2/12"。原始输出归档于 `scanners/`，报告正文见"安全测试"一节表5.9 与附录 H。

一处方法论收获：WPScan 的 oEmbed 启发式会把站点标题当作用户名（confidence 70），本轮已按"低置信度不采纳"处理并在附录 H 说明。
"""
io.open(V, "w", encoding="utf-8", newline="\n").write(t)
print("核验文档已更新")

r = io.open(R, encoding="utf-8").read()
if "scanners/" not in r:
    r = r.replace("| `evidence/` |",
                  "| `scanners/` | WPScan / Nikto / sqlmap 加固前后扫描的原始输出 |\n| `evidence/` |", 1)
    io.open(R, "w", encoding="utf-8", newline="\n").write(r)
    print("README 已更新")
else:
    print("README 已含 scanners")
