#!/bin/bash
set -u
echo "=== 站点重定向 ==="
curl -s -I http://127.0.0.1:8080/ | head -6
echo "=== 拉取 WPScan 镜像 ==="
timeout 600 docker pull wpscanteam/wpscan:latest 2>&1 | tail -3
echo "=== 硬化文件位置 ==="
docker exec wp-app sh -c 'ls -l /etc/apache2/conf-enabled/ 2>/dev/null | tail -5; echo ---; ls -l /var/www/html/wp-content/mu-plugins/ 2>/dev/null'
