#!/bin/bash
set -u
echo "=== 站点状态 ==="
curl -s -o /dev/null -w 'code=%{http_code}\n' http://127.0.0.1:8080/
echo "=== 安全响应头（有 X-Frame-Options 说明加固生效）==="
curl -s -I http://127.0.0.1:8080/ | grep -iE "x-frame-options|x-content-type|referrer-policy" || echo "  无安全头 → 加固未恢复"
echo "=== 容器内硬化文件 ==="
docker exec wp-app sh -c '
ls -l /etc/apache2/conf-available/qa-hardening.conf 2>/dev/null || echo "  conf-available 缺"
ls -l /etc/apache2/conf-enabled/qa-hardening.conf 2>/dev/null || echo "  conf-enabled 缺"
ls -l /var/www/html/wp-content/mu-plugins/qa-hardening.php 2>/dev/null || echo "  mu-plugin 缺"
ls -l /tmp/qa-hardening.* 2>/dev/null || echo "  /tmp 无备份"'
