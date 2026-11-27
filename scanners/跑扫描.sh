#!/bin/bash
# 三个扫描器：加固前 / 加固后 各跑一轮
set -u
OUT=/mnt/e/软件质量保证与测试课程设计/scanners
mkdir -p "$OUT/before" "$OUT/after"
SITE=http://127.0.0.1:8080

restore() {
  docker exec wp-app sh -c '
    [ -f /tmp/qa-hardening.conf ] && mv /tmp/qa-hardening.conf /etc/apache2/conf-available/qa-hardening.conf
    [ -f /tmp/qa-hardening.php ] && mv /tmp/qa-hardening.php /var/www/html/wp-content/mu-plugins/qa-hardening.php
    apache2ctl graceful' >/dev/null 2>&1
}
trap restore EXIT

disable_hardening() {
  docker exec wp-app sh -c '
    if [ -f /etc/apache2/conf-available/qa-hardening.conf ]; then mv /etc/apache2/conf-available/qa-hardening.conf /tmp/qa-hardening.conf; fi
    if [ -f /etc/apache2/conf-enabled/qa-hardening.conf ]; then rm -f /etc/apache2/conf-enabled/qa-hardening.conf; fi
    if [ -f /var/www/html/wp-content/mu-plugins/qa-hardening.php ]; then mv /var/www/html/wp-content/mu-plugins/qa-hardening.php /tmp/qa-hardening.php; fi
    apache2ctl graceful' >/dev/null 2>&1
  sleep 2
}

enable_hardening() {
  docker exec wp-app sh -c '
    [ -f /tmp/qa-hardening.conf ] && mv /tmp/qa-hardening.conf /etc/apache2/conf-available/qa-hardening.conf
    ln -sf ../conf-available/qa-hardening.conf /etc/apache2/conf-enabled/qa-hardening.conf
    [ -f /tmp/qa-hardening.php ] && mv /tmp/qa-hardening.php /var/www/html/wp-content/mu-plugins/qa-hardening.php
    apache2ctl graceful' >/dev/null 2>&1
  sleep 2
}

scan_all() {
  tag=$1
  echo "===== $tag：Nikto ====="
  timeout 900 nikto -h "$SITE" -maxtime 480 -nointeractive -ask no \
    -output "$OUT/$tag/nikto.txt" -Format txt 2>&1 | tail -3
  echo "===== $tag：sqlmap ====="
  timeout 900 sqlmap -u "$SITE/?s=test" --batch --level=1 --risk=1 --threads 4 \
    --output-dir="$OUT/$tag/sqlmap" --flush-session > "$OUT/$tag/sqlmap.txt" 2>&1
  tail -4 "$OUT/$tag/sqlmap.txt"
  echo "===== $tag：WPScan ====="
  mkdir -p "$OUT/$tag/wpscan"
  timeout 900 docker run --rm --network host -v "$OUT/$tag/wpscan:/out" wpscan:local \
    --url "$SITE" --enumerate vp,vt,u --disable-tls-checks --no-banner \
    --random-user-agent --request-timeout 20 --connect-timeout 10 \
    --max-threads 8 --format json --output /out/result.json > "$OUT/$tag/wpscan.txt" 2>&1
  tail -3 "$OUT/$tag/wpscan.txt"
}

echo "########## 阶段 1：加固前 ##########"
disable_hardening
echo "响应头检查（应无 X-Frame-Options）:"; curl -s -I "$SITE/" | grep -iE "x-frame|x-content" || echo "  已无安全头"
scan_all before

echo "########## 阶段 2：恢复加固 ##########"
enable_hardening
echo "响应头检查（应有 X-Frame-Options）:"; curl -s -I "$SITE/" | grep -iE "x-frame|x-content" || echo "  未见安全头"
scan_all after

echo "########## 完成 ##########"
ls -la "$OUT/before" "$OUT/after"
