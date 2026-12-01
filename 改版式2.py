# -*- coding: utf-8 -*-
"""正文：标题加序号、项目进度改按天、补核心代码段。"""

import io

P = r"E:\软件质量保证与测试课程设计\报告-精简版.md"
t = io.open(P, encoding="utf-8").read()


def rep(old: str, new: str) -> None:
    global t
    if old not in t:
        print("未找到:", old[:36])
        return
    t = t.replace(old, new, 1)


# ---------- 1) 标题编号 ----------
rep("# 实践内容概述", "# 2 实践内容概述")
rep("## 测试范围", "## 2.1 测试范围")
rep("## 测试方法", "## 2.2 测试方法")
rep("## 项目进度", "## 2.3 项目进度")
rep("# 工具应用", "# 3 工具应用")
rep("# 实践环境", "# 4 实践环境")
rep("# 实践过程及记录", "# 5 实践过程及记录")
rep("## 需求与用例设计", "## 5.1 需求与用例设计")
rep("## 功能测试", "## 5.2 功能测试")
rep("## 接口与权限测试", "## 5.3 接口与权限测试")
rep("## 性能测试", "## 5.4 性能测试")
rep("## 安全测试", "## 5.5 安全测试")
rep("## 兼容性测试", "## 5.6 兼容性测试")
rep("## 缺陷分析", "## 5.7 缺陷分析")
rep("# 大模型使用过程及经验", "# 6 大模型使用过程及经验")
rep("## 用途与人工把关", "## 6.1 用途与人工把关")
rep("## 生成质量评测", "## 6.2 生成质量评测")
rep("## 经验", "## 6.3 经验")
rep("# 实践总结", "# 7 实践总结")

# ---------- 2) 项目进度改为按天 ----------
old_table = """| 阶段 | 时间 | 主要工作 | 完成情况 |
|---|---|---|---|
| 开题与环境 | 第 1–2 周 | 选题论证、镜像构建、容器编排、数据构造 | 完成 |
| 功能与接口测试 | 第 2 周 | 用例设计、双栈自动化 | 完成 |
| 性能与安全测试 | 第 3 周 | 压测、扫描器、探针、双版本对照 | 完成 |
| 缺陷修复与复测 | 第 3 周 | 配置加固、探针回归 | 完成 |
| 大模型评测 | 第 3–4 周 | 三任务评测、指标修正 | 完成 |
| 报告撰写 | 第 4 周 | 数据核验、图表与排版 | 完成 |"""
new_table = """| 实践内容 | 耗时 |
|---|---|
| 测试需求分析与测试计划制定 | 1 天 |
| 环境搭建、测试用例设计与脚本开发 | 2 天 |
| 测试执行与缺陷记录 | 1 天 |
| 缺陷修复与回归复测 | 0.5 天 |
| 大模型评测与数据分析 | 1 天 |
| 测试结果分析与报告撰写 | 1 天 |
| **合计** | **6.5 天** |"""
rep(old_table, new_table)
rep("项目进度安排见表 2.3。", "各阶段实际投入的工作日见表 2.3（日历跨度为 4 周，表中为净投入时间）。")

# ---------- 3) 核心代码段 ----------
code_block = """
UI 自动化按 Page Object 组织，页面元素与操作分离。登录页的核心代码如下：

```java
public class LoginPage {
    @FindBy(id = "user_login") private WebElement userLogin;
    @FindBy(id = "user_pass")  private WebElement userPass;
    @FindBy(id = "wp-submit")  private WebElement submit;

    public AdminPage loginAs(String user, String pass) {
        userLogin.clear(); userLogin.sendKeys(user);
        userPass.clear();  userPass.sendKeys(pass);
        submit.click();
        return new AdminPage(driver);
    }
}
```

权限矩阵的判定逻辑集中在一条循环里，逐格比对"预期 / 页面 / 接口"三列：
"""
rep("UI 自动化按 Page Object 组织，9 条用例全部通过", code_block + "9 条用例全部通过")

io.open(P, "w", encoding="utf-8", newline="\n").write(t)

import re
heads = [ln for ln in t.splitlines() if re.match(r"^#{1,2} ", ln)]
print("标题：")
for h in heads:
    print("  ", h)
