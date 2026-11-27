#!/bin/bash
# WPScan 免 token 模式：只做版本探测 + 用户枚举，加固前/后各一轮
set -u
OUT=/mnt/e/软件质量保证与测试课程设计/scanners
SITE=http://localhost:8080

restore() {
  docker exec wp-app sh -c '
    [ -f /tmp/qa-hardening.conf ] && mv /tmp/qa-hardening.conf /etc/apache2/conf-available/qa-hardening.conf
    ln -sf ../conf-available/qa-hardening.conf /etc/apache2/conf-enabled/qa-hardening.conf 2>/dev/null
    [ -f /tmp/qa-hardening.php ] && mv /tmp/qa-hardening.php /var/www/html/wp-content/mu-plugins/qa-hardening.php
    apache2ctl graceful' >/dev/null 2>&1
}
trap restore EXIT INT TERM

off() { docker exec wp-app sh -c '
    [ -f /etc/apache2/conf-available/qa-hardening.conf ] && mv /etc/apache2/conf-available/qa-hardening.conf /tmp/qa-hardening.conf
    rm -f /etc/apache2/conf-enabled/qa-hardening.conf
    [ -f /var/www/html/wp-content/mu-plugins/qa-hardening.php ] && mv /var/www/html/wp-content/mu-plugins/qa-hardening.php /tmp/qa-hardening.php
    apache2ctl graceful' >/dev/null 2>&1; sleep 2; }

on() { docker exec wp-app sh -c '
    [ -f /tmp/qa-hardening.conf ] && mv /tmp/qa-hardening.conf /etc/apache2/conf-available/qa-hardening.conf
    ln -sf ../conf-available/qa-hardening.conf /etc/apache2/conf-enabled/qa-hardening.conf
    [ -f /tmp/qa-hardening.php ] && mv /tmp/qa-hardening.php /var/www/html/wp-content/mu-plugins/qa-hardening.php
    apache2ctl graceful' >/dev/null 2>&1; sleep 2; }

run() {
  tag=$1
  mkdir -p "$OUT/$tag/wpscan"
  timeout 600 docker run --rm --network host -v "$OUT/$tag/wpscan:/out" wpscan:local \
    --url "$SITE" --ignore-main-redirect --enumerate u --disable-tls-checks \
    --no-banner --random-user-agent --request-timeout 20 --connect-timeout 10 \
    --format json --output /out/result.json >"$OUT/$tag/wpscan.txt" 2>&1
  echo "  $tag: $(stat -c%s "$OUT/$tag/wpscan/result.json" 2>/dev/null || echo 0) 字节"
}

echo "== 加固前 ==";  off; run before
echo "== 加固后 ==";  on;  run after
echo "== 完成 =="