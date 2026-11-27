#!/bin/bash
# 环境自检 + 安装扫描器
set -u
echo "=== docker ==="
docker info --format '{{.ServerVersion}}' 2>/dev/null || { nohup dockerd >/var/log/dockerd.log 2>&1 & sleep 6; docker info --format '{{.ServerVersion}}'; }
echo "=== 容器 ==="
docker ps --format '{{.Names}}\t{{.Status}}' 2>/dev/null
echo "=== 站点 ==="
curl -s -o /dev/null -w 'site=%{http_code}\n' http://127.0.0.1:8080/
echo "=== apt 源可用性 ==="
timeout 30 apt-get update -qq 2>&1 | tail -2
echo "=== 安装 nikto / sqlmap ==="
DEBIAN_FRONTEND=noninteractive timeout 300 apt-get install -y -qq nikto sqlmap 2>&1 | tail -5
echo "nikto: $(command -v nikto || echo 缺)"
echo "sqlmap: $(command -v sqlmap || echo 缺)"
