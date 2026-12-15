#!/usr/bin/env bash
# 切り替えを元に戻す： sudo bash rollback.sh /root/pictree-switch-backup-XXXX.tar.gz
set -euo pipefail
B="${1:-}"
if [ -z "$B" ]; then  # 指定がなければ、切り替え前の状態のバックアップのうち最新のものを使う
  for f in $(ls -t /root/pictree-switch-backup-*.tar.gz 2>/dev/null); do
    tar -xzOf "$f" --wildcards 'etc/apache2/sites-available/*' 2>/dev/null | grep -q "pictree-switch" || { B="$f"; break; }
  done
fi
[ -f "$B" ] || { echo "バックアップが見つかりません"; exit 1; }
echo "戻します：$B"
systemctl start mariadb 2>/dev/null || true
for s in $(systemctl list-unit-files 'php*-fpm.service' --no-legend 2>/dev/null | awk '{print $1}'); do systemctl start "$s" || true; done
mv /etc/apache2 "/etc/apache2.before-rollback-$(date +%Y%m%d%H%M%S)" && tar -xzf "$B" -C /
apache2ctl configtest && (systemctl reload apache2 2>/dev/null || apache2ctl graceful)
echo "元の設定に戻しました（WordPressの表示に戻ります）"
