#!/bin/bash
set -u
WP="docker exec -u www-data wp-app wp"
Q() { docker exec wp-db mariadb -N -e "$1"; }
echo "=== 当前站点设置 ==="
$WP option get blogname 2>/dev/null
$WP option get blogdescription 2>/dev/null
$WP option get permalink_structure 2>/dev/null
echo "=== 恢复 ==="
$WP option update blogname "WP-QA-Lab 测试环境" >/dev/null 2>&1 && echo "  blogname 已恢复"
$WP option update blogdescription "软件质量保证与测试课程设计实验站点" >/dev/null 2>&1 && echo "  blogdescription 已恢复"
echo "=== 恢复后 ==="
$WP option get blogname 2>/dev/null
$WP option get blogdescription 2>/dev/null
echo "oEmbed provider_name:"
curl -s "http://localhost:8080/wp-json/oembed/1.0/embed?url=http://localhost:8080/?p=1" | grep -o '"provider_name":"[^"]*"' || true
