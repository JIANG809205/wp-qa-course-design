#!/bin/bash
# 扫描器复跑：规范地址 localhost:8080；加固前/后各一轮 nikto + wpscan，sqlmap 跑一次
set -u
OUT=/mnt/e/软件质量保证与测试课程设计/scanners
SITE=http://localhost:8080
mkdir -p "$OUT/before" "$OUT/after"

restore() {
  docker exec wp-app sh -c '
    if [ -f /tmp/qa-hardening.conf ]; then
      mv /tmp/qa-hardening.conf /etc/apache2/conf-available/qa-hardening.conf
      ln -sf ../conf-available/qa-hardening.conf /etc/apache2/conf-enabled/qa-hardening.conf
    fi
    if [ -f /tmp/qa-hardening.php ]; then mv /tmp/qa-hardening.php /var/www/html/wp-content/mu-plugins/qa-hardening.php; fi
    apache2ctl graceful' >/dev/null 2>&1
  sleep 2
}
trap restore EXIT INT TERM

disable_hardening() {
  docker exec wp-app sh -c '
    [ -f /etc/apache2/conf-available/qa-hardening.conf ] && mv /etc/apache2/conf-available/qa-hardening.conf /tmp/qa-hardening.conf
    rm -f /etc/apache2/conf-enabled/qa-hardening.conf
    [ -f /var/www/html/wp-content/mu-plugins/qa-hardening.php ] && mv /var/www/html/wp-content/mu-plugins/qa-hardening.php /tmp/qa-hardening.php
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

run_nikto() {
  tag=$1
  timeout 420 nikto -h "$SITE" -maxtime 300 -nointeractive -ask no \
    -output "$OUT/$tag/nikto.txt" -Format txt >/dev/null 2>&1
  echo "  nikto/$tag: $(grep -c '^+' "$OUT/$tag/nikto.txt" 2>/dev/null || echo 0) 条"
}

run_wpscan() {
  tag=$1
  mkdir -p "$OUT/$tag/wpscan"
  timeout 600 docker run --rm --network host -v "$OUT/$tag/wpscan:/out" wpscan:local \
    --url "$SITE" --ignore-main-redirect --enumerate vp,vt,u --disable-tls-checks \
    --no-banner --random-user-agent --request-timeout 20 --connect-timeout 10 \
    --max-threads 8 --format json --output /out/result.json >"$OUT/$tag/wpscan.txt" 2>&1
  bytes=$(stat -c%s "$OUT/$tag/wpscan/result.json" 2>/dev/null || echo 0)
  echo "  wpscan/$tag: result.json ${bytes} 字节"
}

echo "########## 加固前 ##########"
disable_hardening
curl -s -I "$SITE/" | grep -qi "x-frame-options" && echo "  ⚠ 加固未关闭" || echo "  加固已关闭（无 X-Frame-Options）"
run_nikto before
run_wpscan before

echo "########## 恢复加固 ##########"
enable_hardening
curl -s -I "$SITE/" | grep -qi "x-frame-options" && echo "  加固已恢复" || echo "  ⚠ 加固未恢复"

echo "########## 加固后 ##########"
run_nikto after
run_wpscan after

echo "########## sqlmap（应用层，加固状态）##########"
timeout 600 sqlmap -u "$SITE/?s=test" --batch --level=1 --risk=1 --threads 4 \
  --output-dir="$OUT/sqlmap" --flush-session > "$OUT/sqlmap.txt" 2>&1
grep -E "does not seem to be injectable|all tested parameters|injectable" "$OUT/sqlmap.txt" | tail -2

echo "########## 完成 ##########"
