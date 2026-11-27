#!/bin/bash
set -u
for reg in docker.m.daocloud.io dockerproxy.com docker.1panel.live hub.rat.dev; do
  echo "=== 尝试 $reg ==="
  if timeout 120 docker pull "$reg/wpscanteam/wpscan:latest" 2>&1 | tail -2; then
    if docker image inspect "$reg/wpscanteam/wpscan:latest" >/dev/null 2>&1; then
      docker tag "$reg/wpscanteam/wpscan:latest" wpscan:local
      echo "成功: $reg"
      exit 0
    fi
  fi
done
echo "全部失败"
