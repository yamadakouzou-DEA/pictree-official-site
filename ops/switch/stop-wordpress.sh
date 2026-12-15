#!/usr/bin/env bash
# 切り替え後、問題がないのを確かめてから実行： sudo bash stop-wordpress.sh
# WordPressのデータ（/var/www/html とデータベース）は消さない。止めるだけ。
set -euo pipefail
grep -Rqs "pictree-switch" /etc/apache2/sites-enabled/ || { echo "切り替えがまだのようです。中止します"; exit 1; }
for s in $(systemctl list-unit-files 'php*-fpm.service' --no-legend 2>/dev/null | awk '{print $1}'); do systemctl disable --now "$s" || true; done
for m in $(ls /etc/apache2/mods-enabled/ | grep -oE '^php[0-9.]+' | sort -u); do a2dismod -q "$m" || true; done
systemctl disable --now mariadb 2>/dev/null || systemctl disable --now mysql 2>/dev/null || true
apache2ctl configtest && (systemctl reload apache2 2>/dev/null || apache2ctl graceful)
echo "PHP・MariaDBを止めました（データは残っています）。戻すときは rollback.sh"
