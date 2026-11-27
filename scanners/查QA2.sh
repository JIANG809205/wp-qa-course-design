#!/bin/bash
set -u
Q() { docker exec wp-db mariadb -N -e "$1"; }
echo "=== wp_users ==="
Q "SELECT ID, user_login, user_nicename, display_name FROM wordpress.wp_users ORDER BY ID;"
echo "=== 含 QA2 的任意字段 ==="
Q "SELECT ID,user_login FROM wordpress.wp_users WHERE user_login LIKE '%QA2%' OR display_name LIKE '%QA2%' OR user_nicename LIKE '%QA2%';"
echo "=== 文章作者分布 ==="
Q "SELECT post_author, COUNT(*) FROM wordpress.wp_posts WHERE post_type='post' GROUP BY post_author;"
echo "=== author 归档探测 ==="
for i in 1 2 3 4 5 6 7 8 9 10; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "http://localhost:8080/?author=$i")
  loc=$(curl -s -o /dev/null -w '%{redirect_url}' "http://localhost:8080/?author=$i")
  echo "  ?author=$i -> $code $loc"
done
echo "=== 作者 20 的文章（含草稿）==="
Q "SELECT ID, post_type, post_status, post_title FROM wordpress.wp_posts WHERE post_author=20 LIMIT 5;"
echo "=== postmeta / options 中含 QA2 ==="
Q "SELECT COUNT(*) FROM wordpress.wp_postmeta WHERE meta_value LIKE '%QA2%';"
Q "SELECT option_name FROM wordpress.wp_options WHERE option_value LIKE '%QA2%' LIMIT 5;"
echo "=== oEmbed 探测 ==="
curl -s "http://localhost:8080/wp-json/oembed/1.0/embed?url=http://localhost:8080/?p=1" | head -c 400; echo
echo "=== REST 用户 ==="
curl -s "http://localhost:8080/wp-json/wp/v2/users" | head -c 300; echo
