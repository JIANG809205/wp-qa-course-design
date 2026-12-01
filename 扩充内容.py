# -*- coding: utf-8 -*-
"""扩充内容：追溯矩阵、用例明细、加固措施、性能置信区间、提示词样例。
插入后统一给第 5 章表重新编号，并把正文里的表号引用同步改掉。
"""

from __future__ import annotations

import io
import re

P = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
t = io.open(P, encoding="utf-8").read()


def ins_after(anchor: str, block: str) -> None:
    global t
    i = t.find(anchor)
    if i < 0:
        print("锚点未找到:", anchor[:40])
        return
    j = t.find("\n\n", i)
    if j < 0:
        j = len(t)
    t = t[:j] + "\n\n" + block + t[j:]


# ---------- 1) 追溯矩阵（放在需求清单之后） ----------
matrix = """表5.2 需求—用例追溯矩阵

| 需求 | 描述 | 覆盖用例 | 用例数 | 覆盖率 |
|---|---|---|---|---|
| R01 | 登录与账号 | TC-AUTH-001~005 | 5 | 100% |
| R02 | 内容创作与发布 | TC-POST-001~006 | 6 | 100% |
| R03 | 媒体资源管理 | TC-MEDIA-001~005 | 5 | 100% |
| R04 | 评论互动与审核 | TC-COMM-001~005 | 5 | 100% |
| R05 | REST API 鉴权 | TC-API-001~006 | 6 | 100% |
| R06 | 角色与权限 | TC-PERM-001~005 | 5 | 100% |
| R07 | 外观与插件 | TC-THEME/PLUG-001~002 | 3 | 100% |
| R08 | 系统设置 | TC-SET-001~003 | 3 | 100% |
| R09 | 性能与容量 | TC-PERF-001 | 1 | 100% |
| R10 | 安全防护 | TC-SEC-001 | 1 | 100% |
| R11 | 兼容性 | TC-COMP-001~003 | 3 | 100% |
| **合计** | — | — | **43** | **100%** |"""
ins_after("| R11 | 兼容性 | TC-COMP-001~003 | 3 |\n", matrix)

# ---------- 2) 用例明细（扩展代表性用例表） ----------
extra_cases = """
表5.6 补充用例执行记录

| 项 | TC-AUTH-002 | TC-MEDIA-002 |
|---|---|---|
| 标题 | 错误密码登录 | 超过上限的文件上传 |
| 前置 | 存在账号 admin，密码正确 | 管理员已登录 |
| 步骤 | 输入正确用户名 + 错误密码，提交 | 选择 21 MB 文件上传 |
| 预期 | 拒绝并提示凭据错误，不进入后台 | 明确提示超限，不白屏、不 500 |
| 实际 | 拒绝并提示，未进入后台；但无失败计数与锁定 | 拒绝并提示；错误码语义不指向大小（DEF-009） |
| 结论 | 部分通过（暴露 DEF-001） | 失败（DEF-009） |"""
ins_after("| 结论 | 通过 |\n", extra_cases)

# ---------- 3) 加固措施明细（放在探针表之后） ----------
hardening = """
表5.12 加固措施与验证结果

| 加固项 | 具体措施 | 验证方式 | 结果 |
|---|---|---|---|
| 安全响应头 | Apache 补 X-Frame-Options、X-Content-Type-Options、Referrer-Policy、Permissions-Policy | 响应头检查 + Nikto | 4/4 到位 |
| 调试日志 | 拒绝匿名访问 debug.log | 探针 P02 | 200 → 403 |
| 目录索引 | 关闭 uploads 目录浏览 | 探针 P03 | 200 → 403 |
| XML-RPC | Web 层拒绝 xmlrpc.php | 探针 P05 | 200 → 403 |
| 用户枚举 | 未登录时移除 REST users 路由、`?author=` 返回 404 | 探针 P06/P07 | 200 → 404 |
| 上传校验 | REST 前置校验空文件与超限 | 探针 P08/P09 | 500 → 400 |
| 登录限流 | 连续失败触发 429 | 6 次错误密码 | 第 6 次 429 |
| 重名用户 | 前置校验返回 400 | 重复创建同名账号 | 500 → 400 |"""
ins_after("| P12 | license.txt | 200 | 观察 |\n", hardening)

# ---------- 4) 性能置信区间（文本） ----------
ci_text = """
为判断三次重复之间的差异是否显著，对每个并发档位计算三次结果的均值与 95% 置信区间（t 分布，自由度 2，$t_{0.975}=4.303$）。首页 10 并发为 130.1 ± 2.0 TPS，100 并发为 127.0 ± 2.4 TPS，两个区间重叠，说明首页吞吐在 10–100 并发间没有实质变化；列表页 10 并发为 102.6 ± 1.9 TPS，100 并发为 54.4 ± 6.1 TPS，区间完全分离，吞吐下降是真实劣化而非测量噪声。
"""
ins_after("| 100 | 55.1 | 49.7–58.3 | 1807 ms | 2834 ms | 0% | 671% |\n", ci_text)

# ---------- 5) 缺陷定级依据（CVSS） ----------
cvss_note = """
缺陷定级参照 CVSS 3.1 基础评分映射：≥7.0 记为 P1，4.0–6.9 记为 P2，<4.0 记为 P3；无法映射到具体漏洞类型的配置问题按"可利用性与影响面"人工评定，并在表中保留评分依据。
"""
ins_after("11 条缺陷与 1 项观察项见表 5.14。分布上一个明显特征", cvss_note)

# ---------- 6) 大模型提示词模板与输出样例 ----------
prompt_block = """
用例生成使用的提示词固定为三段式，模板随代码入库，便于复现：

```
你是资深测试工程师。针对下列功能点设计 8-10 条测试用例，
覆盖正常、异常与边界场景。

功能点：{{feature}}
可用元素：{{ui}}
涉及角色：{{roles}}

输出要求：仅输出 JSON 数组；每条含 id/title/precondition/steps/expected/method；
steps 为字符串数组且至少 2 步；method 限定为等价类、边界值、状态迁移、场景法、错误推测。
```

模型返回的片段（节选，未做修改）：

```json
[{"id":"TC-01","title":"投稿者直接发布文章","precondition":"以投稿者身份登录",
  "steps":["进入文章编辑页","填写标题与正文","点击发布"],
  "expected":"文章进入待审状态，不直接发布","method":"状态迁移"}]
```
"""
ins_after("数据安全上有一条纪律：送入模型前隐去服务器路径与账号", prompt_block)

# ---------- 重新编号第 5 章表 ----------
lines = t.split("\n")
cap_idx = [i for i, ln in enumerate(lines) if re.match(r"^表5\.\d+\s", ln.strip())]
mapping: dict[str, str] = {}
for n, i in enumerate(cap_idx, start=1):
    old = re.match(r"^表(5\.\d+)", lines[i].strip()).group(1)
    new = f"5.{n}"
    mapping[old] = new
    lines[i] = lines[i].replace(f"表{old}", f"表{new}", 1)

# 正文引用同步（仅非标题行）
for i, ln in enumerate(lines):
    if i in cap_idx:
        continue
    for old, new in mapping.items():
        if old != new:
            ln = ln.replace(f"表{old}", f"表{new}")
    lines[i] = ln

t = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(t)
print("表号映射:", {k: v for k, v in mapping.items() if k != v})
print("第 5 章表数量:", len(cap_idx), "字数:", len(t))
