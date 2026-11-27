#!/bin/bash
set -u
Q() { docker exec wp-db mariadb -N -e "$1"; }
echo "=== 清理前用户 ==="
Q "SELECT user_login FROM wordpress.wp_users ORDER BY ID;"
Q "DELETE um FROM wordpress.wp_usermeta um JOIN wordpress.wp_users u ON u.ID=um.user_id WHERE u.user_login LIKE 'QA2%';"
Q "DELETE FROM wordpress.wp_users WHERE user_login LIKE 'QA2%';"
echo "=== 清理后用户 ==="
Q "SELECT user_login FROM wordpress.wp_users ORDER BY ID;"
Q "SELECT CONCAT('文章:',COUNT(*)) FROM wordpress.wp_posts WHERE post_type='post' AND post_status='publish';"
Q "SELECT CONCAT('评论:',COUNT(*)) FROM wordpress.wp_comments;"
