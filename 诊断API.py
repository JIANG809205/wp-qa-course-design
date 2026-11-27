# -*- coding: utf-8 -*-
"""诊断：测试 GitHub tree API 的最小用例（1 个文件 / base_tree）。"""

import json
import subprocess
import urllib.error
import urllib.request

OWNER, REPO = "JIANG809205", "wp-qa-course-design"
GH = r"C:\Program Files\GitHub CLI\gh.exe"
token = subprocess.run([GH, "auth", "token"], capture_output=True, text=True).stdout.strip()


def api(method, path, payload=None):
    url = f"https://api.github.com/repos/{OWNER}/{REPO}{path}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, method, path, "->", e.read().decode("utf-8", "replace")[:300])
        return None


ref = api("GET", "/git/ref/heads/master")
sha = ref["object"]["sha"]
commit = api("GET", f"/git/commits/{sha}")
tree_sha = commit["tree"]["sha"]
print("远程 HEAD", sha[:7], "tree", tree_sha[:7])
print("commit 中文件数（顶级条目）:", len(commit["tree"].get("tree", []) if "tree" in commit["tree"] else []))

# 1) 只更新一个文本文件
blob = api("POST", "/git/blobs", {"content": "# test\n", "encoding": "utf-8"})
print("blob:", (blob or {}).get("sha", "")[:7])
t1 = api("POST", "/git/trees", {"base_tree": tree_sha,
                                "tree": [{"path": "README.md", "mode": "100644", "type": "blob",
                                          "sha": blob["sha"]}]})
print("单文件 tree:", (t1 or {}).get("sha", "失败"))

# 2) 加一个二进制文件（PNG）
raw = open(r"E:\软件质量保证与测试课程设计\diagrams\ci-pipeline.png", "rb").read()
import base64
b2 = api("POST", "/git/blobs", {"content": base64.b64encode(raw).decode(), "encoding": "base64"})
print("二进制 blob:", (b2 or {}).get("sha", "")[:7], "大小", len(raw))
t2 = api("POST", "/git/trees", {"base_tree": tree_sha,
                                "tree": [{"path": "diagrams/ci-pipeline.png", "mode": "100644",
                                          "type": "blob", "sha": b2["sha"]}]})
print("二进制 tree:", (t2 or {}).get("sha", "失败"))

# 3) 大文件（docx）
raw = open(r"E:\软件质量保证与测试课程设计\课程设计报告-241303109-蒋晓涵.docx", "rb").read()
b3 = api("POST", "/git/blobs", {"content": base64.b64encode(raw).decode(), "encoding": "base64"})
print("docx blob:", (b3 or {}).get("sha", "")[:7], "大小", len(raw))
t3 = api("POST", "/git/trees", {"base_tree": tree_sha,
                                "tree": [{"path": "课程设计报告-241303109-蒋晓涵.docx", "mode": "100644",
                                          "type": "blob", "sha": b3["sha"]}]})
print("docx tree:", (t3 or {}).get("sha", "失败"))
