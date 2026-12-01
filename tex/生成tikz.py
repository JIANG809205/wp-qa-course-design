# -*- coding: utf-8 -*-
"""生成 8 张科研风格 TikZ 图（黑白灰 + 单一强调色，无花哨配色）。"""

from __future__ import annotations

import os

OUT = r"E:\软件质量保证与测试课程设计\tex"

PREAMBLE = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{ctex}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,calc,fit,backgrounds}
\setCJKmainfont{Noto Sans CJK SC}
\setCJKsansfont{Noto Sans CJK SC}
\begin{document}
"""

STYLE = r"""
\tikzset{
  box/.style={rectangle, rounded corners=2pt, draw=black!65, fill=white,
              line width=0.5pt, minimum height=0.95cm, inner sep=4pt,
              align=center, font=\small, text=black!90},
  key/.style={box, fill=black!7, draw=black!75},
  neg/.style={box, draw=black!65, dashed, text=black!75},
  arr/.style={-{Stealth[length=2.2mm]}, draw=black!70, line width=0.55pt},
  arrd/.style={arr, dashed},
  lbl/.style={font=\scriptsize, text=black!70, fill=white, inner sep=2pt},
  note/.style={rectangle, draw=black!35, fill=black!4, align=left,
               font=\scriptsize, inner sep=5pt, text=black!85},
}
"""


def wrap(body: str) -> str:
    return PREAMBLE + STYLE + body + "\n\\end{document}\n"


FIG: dict[str, str] = {}

# ---------------- 1. 总体流程 ----------------
FIG["flow-test"] = r"""
\begin{tikzpicture}[node distance=6mm]
  \node[box] (s1) {需求分析\\[-1pt]{\scriptsize R01--R11}};
  \node[box, right=of s1] (s2) {测试计划\\[-1pt]{\scriptsize 范围/策略/准出}};
  \node[box, right=of s2] (s3) {用例设计\\[-1pt]{\scriptsize 等价类/边界/状态}};
  \node[box, right=of s3] (s4) {环境准备\\[-1pt]{\scriptsize 容器/数据}};
  \node[box, right=of s4] (s5) {测试执行\\[-1pt]{\scriptsize 功能/接口/性能}};
  \node[box, right=of s5] (s6) {缺陷管理\\[-1pt]{\scriptsize 登记/定级/修复}};
  \node[box, right=of s6] (s7) {评估与报告};

  \foreach \a/\b in {s1/s2,s2/s3,s3/s4,s4/s5,s5/s6,s6/s7}
    \draw[arr] (\a) -- (\b);

  \node[box, below=12mm of s5] (rt) {回归复测};
  \node[box, right=of rt] (fix) {配置加固};
  \draw[arr] (s6.south) -- ++(0,-4mm) -| (fix.north);
  \draw[arr] (fix) -- (rt);
  \draw[arr] (rt.north) -- (s5.south);

  \node[note, below=6mm of rt, text width=11.6cm]
    {原则：每个环节产出可机读中间结果（xlsx / json / jtl），结论写入报告前必须能由核验脚本回溯到原始文件。\\[1pt]
     缺陷闭环：登记 $\rightarrow$ 修复 $\rightarrow$ 复测 $\rightarrow$ 关闭，本次关闭率 90.9\%。};
\end{tikzpicture}
"""

# ---------------- 2. 状态迁移 ----------------
FIG["flow-state"] = r"""
\begin{tikzpicture}[node distance=14mm]
  \node[box] (draft) {草稿\\[-1pt]{\scriptsize draft}};
  \node[box, right=of draft] (pending) {待审\\[-1pt]{\scriptsize pending}};
  \node[box, right=of pending] (publish) {已发布\\[-1pt]{\scriptsize publish}};
  \node[box, right=of publish] (trash) {回收站\\[-1pt]{\scriptsize trash}};
  \node[neg, below=12mm of trash] (del) {永久删除};

  \draw[arr] (draft) -- node[lbl,above]{提交复审} (pending);
  \draw[arr] (pending) -- node[lbl,above]{审核通过} (publish);
  \draw[arr] (publish) -- node[lbl,above]{移入回收站} (trash);
  \draw[arrd] (trash) to[bend left=28] node[lbl,above]{还原} (publish);
  \draw[arrd] (trash) -- node[lbl,right]{彻底删除} (del);

  \draw[arrd] (pending.north) .. controls +(0,10mm) and +(0,10mm) ..
      node[lbl,above]{投稿者直接发布（应拒绝）} (publish.north);
  \draw[arrd] (draft.south) .. controls +(0,-10mm) and +(0,-10mm) ..
      node[lbl,below]{跳过审核（应拒绝）} (publish.south);

  \node[note, below=8mm of draft, text width=12.4cm, anchor=north west]
    {实线：合法迁移；虚线：非法迁移（越权或跳步）。\\[1pt]
     对应用例：TC-POST-002、TC-POST-006、TC-PERM-001。};
\end{tikzpicture}
"""

# ---------------- 3. 缺陷生命周期 ----------------
FIG["defect-flow"] = r"""
\begin{tikzpicture}[node distance=7mm]
  \node[box] (d1) {发现\\[-1pt]{\scriptsize 用例失败/探针命中}};
  \node[box, right=of d1] (d2) {登记\\[-1pt]{\scriptsize 编号+证据}};
  \node[box, right=of d2] (d3) {定级\\[-1pt]{\scriptsize P1/P2/P3}};
  \node[box, right=of d3] (d4) {修复\\[-1pt]{\scriptsize 配置/补丁}};
  \node[box, right=of d4] (d5) {复测\\[-1pt]{\scriptsize 同一判据}};
  \node[key, right=of d5] (d6) {关闭/遗留};
  \foreach \a/\b in {d1/d2,d2/d3,d3/d4,d4/d5,d5/d6}
    \draw[arr] (\a) -- (\b);

  \node[neg, below=10mm of d3] (dup) {撤销/降级};
  \draw[arrd] (d3) -- (dup);
  \draw[arrd] (dup) -| (d2.south);

  \node[note, below=6mm of d1, text width=12.4cm, anchor=north west]
    {本次：11 条缺陷 + 1 观察项；关闭 10 条（90.9\%），遗留 1 条（DEF-010 Server 头，需改镜像层）。\\[1pt]
     修复后同一套 12 项探针命中数：11/12 $\rightarrow$ 2/12。};
\end{tikzpicture}
"""

# ---------------- 4. 环境拓扑 ----------------
FIG["env-topology"] = r"""
\begin{tikzpicture}
  \node[draw=black!45, line width=0.6pt, rounded corners=3pt,
        minimum width=12.6cm, minimum height=7.0cm, anchor=north west] (host) at (0,0) {};
  \node[anchor=north west, font=\small\bfseries, text=black!85] at (0.25,-0.28) {Windows 11 宿主机（8 核 / 16 GB）};

  \node[draw=black!45, dashed, rounded corners=3pt, minimum width=11.4cm,
        minimum height=5.9cm, anchor=north west] (wsl) at (0.55,-0.95) {};
  \node[anchor=north west, font=\scriptsize, text=black!75] at (0.8,-1.05)
    {WSL2 Ubuntu 22.04 \textperiodcentered\ Docker 29.1.3 \textperiodcentered\ Compose 2.40.3};

  \node[box, anchor=north west, text width=3.0cm] (app) at (4.55,-1.55)
    {\textbf{wp-app}\\[-1pt]{\scriptsize Apache 2.4.52 + PHP 8.1.2}\\[-1pt]{\scriptsize WordPress 7.1.5}\\[-1pt]{\scriptsize 端口 8080}};
  \node[box, anchor=north west, text width=3.0cm] (db) at (4.55,-3.55)
    {\textbf{wp-db}\\[-1pt]{\scriptsize MariaDB 10.6.23}\\[-1pt]{\scriptsize max\_connections=300}};
  \node[box, anchor=north west, text width=3.0cm] (redis) at (4.55,-5.35)
    {\textbf{wp-redis}\\[-1pt]{\scriptsize Redis 7（未启用）}};

  \node[box, anchor=north west, text width=2.6cm] (vol) at (0.95,-1.75)
    {数据卷 wp\_data\\[-1pt]{\scriptsize /var/www/html}};
  \node[box, anchor=north west, text width=2.6cm] (net) at (0.95,-4.15)
    {自定义网络\\[-1pt]{\scriptsize wp-test\_default}};

  \draw[arr] (vol.east) -- node[lbl,above]{挂载} (app.west);
  \draw[arr] (net.east) -- (db.west);
  \draw[arr] (app.south) -- node[lbl,right]{SQL 3306} (db.north);
  \draw[arrd] (db.south) -- node[lbl,right]{缓存} (redis.north);

  \node[box, anchor=north west, text width=3.4cm] (jm) at (13.1,-1.65)
    {JMeter 5.6.3\\[-1pt]{\scriptsize 60 秒定长 × 3 次 × 3 级}};
  \node[box, anchor=north west, text width=3.4cm] (se) at (13.1,-3.05)
    {Selenium 4.27 + TestNG\\[-1pt]{\scriptsize Chrome / Firefox}};
  \node[box, anchor=north west, text width=3.4cm] (pt) at (13.1,-4.25)
    {pytest + requests\\[-1pt]{\scriptsize REST 用例 26 条}};
  \node[box, anchor=north west, text width=3.4cm] (pb) at (13.1,-5.45)
    {安全探针/权限矩阵\\[-1pt]{\scriptsize Python requests}};

  \foreach \n in {jm,se,pt,pb} \draw[arr] (\n.west) -- ++(-0.6,0) |- (app.east);
\end{tikzpicture}
"""

# ---------------- 5. 大模型介入点 ----------------
FIG["llm-workflow"] = r"""
\begin{tikzpicture}[node distance=5mm]
  \node[box] (a1) {需求分析};
  \node[box, right=of a1] (a2) {测试设计};
  \node[key, right=of a2] (a3) {用例编写};
  \node[key, right=of a3] (a4) {脚本实现};
  \node[key, right=of a4] (a5) {环境与数据};
  \node[box, below=12mm of a1] (b1) {测试执行};
  \node[key, below=12mm of a2] (b2) {失败分析};
  \node[key, below=12mm of a3] (b3) {缺陷报告};
  \node[box, below=12mm of a4] (b4) {回归测试};
  \node[key, below=12mm of a5] (b5) {总结};

  \foreach \a/\b in {a1/a2,a2/a3,a3/a4,a4/a5,b1/b2,b2/b3,b3/b4,b4/b5}
    \draw[arr] (\a) -- (\b);
  \draw[arr] (a5.south) -- ++(0,-4mm) -| (b1.north);

  \node[note, below=8mm of b1, text width=12.6cm, anchor=north west]
    {灰色底：人机协作环节——模型出初稿或初判，人再定稿；白色底：仅人工环节——可测性判断、判定规则、最终归因、回归范围。\\[1pt]
     纪律：模型产出不直接进交付物；定位器须经真实 DOM 校验，URL 须指向被测环境。};
\end{tikzpicture}
"""

# ---------------- 6. CI 流水线 ----------------
FIG["ci-pipeline"] = r"""
\begin{tikzpicture}[node distance=9mm]
  \node[box] (push) {push / PR 触发};
  \node[box, right=of push, yshift=1.4cm] (j1) {job1 静态检查};
  \node[box, right=of push, yshift=-1.4cm] (j2) {job2 端到端冒烟};
  \node[box, right=of j1, yshift=-1.4cm] (j3) {job3 评测脚本自检};
  \node[key, right=of j3] (end) {结果};

  \draw[arr] (push.east) -- ++(0.45,0) |- (j1.west);
  \draw[arr] (push.east) -- ++(0.45,0) |- (j2.west);
  \draw[arr] (j1.east) -- (j3.west);
  \draw[arr] (j2.east) -- (j3.west);
  \draw[arr] (j3) -- (end);

  \node[note, below=6mm of j2, text width=11.4cm, anchor=north west]
    {job3 用于验证指标脚本本身：若评测脚本算错，再完整的评测也只会输出一个漂亮的错数。\\[1pt]
     CI 仅做脚本自检与冒烟，WordPress 不进入构建与部署，不构成 CD 流水线。};
\end{tikzpicture}
"""

# ---------------- 7. 压测链路 ----------------
FIG["perf-chain"] = r"""
\begin{tikzpicture}[node distance=9mm]
  \node[box] (jm) {JMeter\\[-1pt]{\scriptsize 10/50/100 线程}};
  \node[box, right=of jm] (ap) {Apache 2.4.52\\[-1pt]{\scriptsize prefork + mod\_php}};
  \node[box, right=of ap] (wp) {WordPress 7.1.5\\[-1pt]{\scriptsize 查询 + 渲染}};
  \node[box, below=12mm of wp] (db) {MariaDB 10.6};
  \node[box, left=of db] (jtl) {jtl 原始记录\\[-1pt]{\scriptsize 时间戳 + 耗时}};
  \node[box, below=12mm of ap] (cpu) {docker stats\\[-1pt]{\scriptsize CPU 采样}};

  \draw[arr] (jm) -- (ap);
  \draw[arr] (ap) -- (wp);
  \draw[arr] (wp) -- node[lbl,right]{SQL} (db);
  \draw[arrd] (jm) |- (jtl);
  \draw[arrd] (cpu) -- (ap);

  \node[note, below=8mm of jtl, text width=11.8cm, anchor=north west]
    {结论：容器 CPU 稳定在 590\%--680\%（8 核中 6--6.8 核），TPS 不随并发增长，瓶颈为单请求 CPU 开销；\\[1pt]
     列表页 100 并发 P95 达 2834 ms，进入排队劣化区。};
\end{tikzpicture}
"""

# ---------------- 8. 修复前后对比 ----------------
FIG["fix-compare"] = r"""
\begin{tikzpicture}[node distance=3mm]
  \node[font=\footnotesize\bfseries] (h1) at (0,0) {探针};
  \node[font=\footnotesize\bfseries] (h2) at (5.2,0) {加固前};
  \node[font=\footnotesize\bfseries] (h3) at (8.6,0) {加固后};

  \def\rows{
    {P01 安全响应头/缺失 4 项/0 项},
    {P02 debug.log/200/403},
    {P03 目录索引/200/403},
    {P04 readme.html/200/200（遗留）},
    {P05 XML-RPC/200/403},
    {P06 作者枚举/301/404},
    {P07 REST 用户/200/404},
    {P08 空文件上传/500/400},
    {P09 重名用户/500/400},
    {P10 登录限流/无限制/429},
    {P11 非法参数/400/400},
    {P12 license.txt/200/200（遗留}}
  }

  \foreach \i/\r in {1/P01 安全响应头,2/P02 debug.log,3/P03 目录索引,4/P04 readme.html,
                     5/P05 XML-RPC,6/P06 作者枚举,7/P07 REST 用户,8/P08 空文件上传,
                     9/P09 重名用户,10/P10 登录限流,11/P11 非法参数,12/P12 license.txt}
  {
    \node[box, minimum width=3.9cm, anchor=west] (a\i) at (0,-\i*0.62) {\scriptsize \r};
  }

  \foreach \i/\v in {1/缺失 4 项,2/200,3/200,4/200,5/200,6/301,7/200,8/500,9/500,10/无限制,11/400,12/200}
    \node[box, minimum width=2.2cm, fill=black!7, draw=black!55] (b\i) at (5.2,-\i*0.62) {\scriptsize \v};

  \foreach \i/\v in {1/0 项,2/403,3/403,4/200（遗留）,5/403,6/404,7/404,8/400,9/400,10/429,11/400,12/200（遗留）}
    \node[box, minimum width=2.2cm] (c\i) at (8.6,-\i*0.62) {\scriptsize \v};

  \node[note, anchor=north west, text width=11.4cm] at (-0.2,-8.2)
    {命中数 11/12 $\rightarrow$ 2/12；余下 readme.html 与 license.txt 属有意保留的低危信息暴露，记为遗留风险而非缺陷。};
\end{tikzpicture}
"""


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for name, body in FIG.items():
        path = os.path.join(OUT, f"{name}.tex")
        with open(path, "w", encoding="utf-8") as f:
            f.write(wrap(body))
        print("写出", os.path.basename(path))


if __name__ == "__main__":
    main()
