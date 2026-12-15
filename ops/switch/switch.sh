#!/usr/bin/env bash
# ピクトレ公式サイト：旧WordPressから新サイト（Netlify）への切り替え
# 使い方（Lightsailのブラウザ接続で）：
#   curl -fsSL https://raw.githubusercontent.com/yamadakouzou-DEA/pictree-official-site/main/ops/switch/switch.sh -o /tmp/switch.sh
#   sudo bash /tmp/switch.sh
# やること：Apache設定のバックアップ → 中継設定（acme-challengeは除外）→ configtest → reload → 動作確認
# どこかで失敗したら、自動でバックアップから元に戻す。WordPress・PHP・MariaDBには触らない。
set -uo pipefail

SITE_HOST="pictree.greenwaygrid.global"
UPSTREAM="https://pictree-official-site.netlify.app"
WEBROOT="/var/www/html"
INC_DIR="/etc/apache2/pictree"
MARK="# pictree-switch"
TS="$(date +%Y%m%d%H%M%S)"
BACKUP="/root/pictree-switch-backup-${TS}.tar.gz"
# 検証用（本番では使わない）
SKIP_NOINDEX_CHECK="${SKIP_NOINDEX_CHECK:-0}"
SKIP_CERTBOT="${SKIP_CERTBOT:-0}"
SKIP_TOP="${SKIP_TOP:-0}"
TEST_EXTRA_INC="${TEST_EXTRA_INC:-}"
CURL_OPTS=(-s --max-time 20)
[ -n "${TEST_CURL_OPTS:-}" ] && read -r -a CURL_OPTS <<<"${TEST_CURL_OPTS}"

say()  { echo "[$(date +%H:%M:%S)] $*"; }
fail() { echo; echo "!!! 失敗：$*"; rollback; echo "!!! 元の設定に戻しました。画面の内容を山田さん（Claude）に送ってください。"; exit 1; }
rollback() {
  if [ -f "$BACKUP" ]; then
    say "バックアップから戻します：$BACKUP"
    mv /etc/apache2 "/etc/apache2.pictree-failed-$TS" && tar -xzf "$BACKUP" -C / && apache2ctl configtest >/dev/null 2>&1 && systemctl reload apache2 2>/dev/null || apache2ctl graceful
  fi
}

[ "$(id -u)" = 0 ] || { echo "sudo で実行してください： sudo bash $0"; exit 1; }
command -v apache2ctl >/dev/null || { echo "Apacheが見つかりません"; exit 1; }

say "1/8 新サイトが応答しているか確認"
code=$(curl "${CURL_OPTS[@]}" -o /dev/null -w '%{http_code}' "$UPSTREAM/terms/")
[ "$code" = 200 ] || { echo "新サイト（$UPSTREAM）が応答しません（$code）。中止します（何も変更していません）"; exit 1; }
code=$(curl "${CURL_OPTS[@]}" -o /dev/null -w '%{http_code}' "$UPSTREAM/")
[ "$code" = 200 ] || [ "$SKIP_TOP" = 1 ] || { echo "新サイトのトップ（/）がまだありません（$code）。中止します（何も変更していません）"; exit 1; }
if [ "$SKIP_NOINDEX_CHECK" != 1 ] && curl "${CURL_OPTS[@]}" -I "$UPSTREAM/" | grep -qi '^x-robots-tag'; then
  echo "新サイトに検索除け（noindex）が残っています。先に外してください。中止します（何も変更していません）"; exit 1
fi

if grep -Rqs "pictree-switch" /etc/apache2/sites-enabled/; then
  echo "すでに切り替え済みです（もう一度実行する必要はありません）。元に戻すときは rollback.sh"; exit 0
fi
say "2/8 今のApache設定をバックアップ：$BACKUP"
tar -czf "$BACKUP" -C / etc/apache2 || { echo "バックアップに失敗。中止します（何も変更していません）"; exit 1; }

say "3/8 対象の設定ファイルを探す"
VH443=$(apache2ctl -S 2>/dev/null | grep -E ':443|port 443' | grep -oE '\(/[^:]+' | tr -d '(' | sort -u)
VH80=$(apache2ctl -S 2>/dev/null | grep -E ':80[^0-9]|port 80 ' | grep -oE '\(/[^:]+' | tr -d '(' | sort -u)
[ -n "$VH443" ] || fail "443番（https）の設定ファイルが見つかりません"
[ -n "$VH80" ]  || fail "80番（http）の設定ファイルが見つかりません"
echo "  https: $VH443"; echo "  http : $VH80"

say "4/8 必要なモジュールを有効化"
a2enmod -q proxy proxy_http ssl headers rewrite >/dev/null || fail "a2enmod"

say "5/8 中継の設定を書き込む"
mkdir -p "$INC_DIR" "$WEBROOT/.well-known/acme-challenge"
cat > "$INC_DIR/proxy-https.inc" <<CONF
$MARK
# 証明書の更新用（certbot webroot）だけはこのサーバーが返す
ProxyPass /.well-known/acme-challenge/ !
# それ以外はすべて新サイト（Netlify）へ中継
SSLProxyEngine On
ProxyPreserveHost Off
ProxyPass        / $UPSTREAM/ timeout=30
ProxyPassReverse / $UPSTREAM/
# 中継先の転送先URLが Netlify のアドレスにならないようにする
Header edit Location ^$UPSTREAM https://$SITE_HOST
CONF
[ -n "$TEST_EXTRA_INC" ] && printf '%s\n' "$TEST_EXTRA_INC" >> "$INC_DIR/proxy-https.inc"
cat > "$INC_DIR/http-redirect.inc" <<CONF
$MARK
# 証明書の更新用（certbot webroot）以外は https へ転送
RewriteEngine On
RewriteCond %{REQUEST_URI} !^/\.well-known/acme-challenge/
RewriteRule ^ https://$SITE_HOST%{REQUEST_URI} [R=301,L]
CONF
add_include() { # $1=file $2=inc
  grep -q "Include $2" "$1" && return 0
  python3 - "$1" "$2" <<'PY' || return 1
import sys,re
f,inc=sys.argv[1],sys.argv[2]
s=open(f).read()
i=s.rfind("</VirtualHost>")
if i<0: sys.exit(1)
s=s[:i]+"\t# pictree-switch\n\tInclude "+inc+"\n"+s[i:]
open(f,"w").write(s)
PY
}
for f in $VH443; do add_include "$f" "$INC_DIR/proxy-https.inc" || fail "$f への追記"; done
for f in $VH80;  do add_include "$f" "$INC_DIR/http-redirect.inc" || fail "$f への追記"; done

say "6/8 設定の文法チェック"
apache2ctl configtest 2>&1 | tail -3
apache2ctl configtest >/dev/null 2>&1 || fail "configtest"

say "7/8 反映（reload）"
systemctl reload apache2 2>/dev/null || apache2ctl graceful || fail "reload"
sleep 2

say "8/8 動作確認"
R=(--resolve "$SITE_HOST:443:127.0.0.1" --resolve "$SITE_HOST:80:127.0.0.1")
chk() { # $1=説明 $2=結果 $3=期待
  if [ "$2" = "$3" ]; then echo "  OK  $1"; else echo "  NG  $1（結果：$2／期待：$3）"; BAD=1; fi; }
BAD=0
body=$(curl "${CURL_OPTS[@]}" -k "${R[@]}" "https://$SITE_HOST/terms/")
chk "特商法ページが新サイトから表示される" "$(echo "$body" | grep -c 'Growth Ring Grid Pte. Ltd.' | awk '{print ($1>0)?"yes":"no"}')" yes
[ "$SKIP_TOP" = 1 ] || chk "トップが表示される" "$(curl "${CURL_OPTS[@]}" -k "${R[@]}" -o /dev/null -w '%{http_code}' "https://$SITE_HOST/")" 200
chk "ニュース記事が表示される" "$(curl "${CURL_OPTS[@]}" -k "${R[@]}" -o /dev/null -w '%{http_code}' "https://$SITE_HOST/news/8476/")" 200
loc=$(curl "${CURL_OPTS[@]}" -k "${R[@]}" -o /dev/null -w '%{redirect_url}' "https://$SITE_HOST/news/page/2/")
chk "旧URLの転送先がこのサイトのアドレスになる" "$loc" "https://$SITE_HOST/news/"
loc=$(curl "${CURL_OPTS[@]}" "${R[@]}" -o /dev/null -w '%{redirect_url}' "http://$SITE_HOST/policy/")
chk "http は https に転送される" "$loc" "https://$SITE_HOST/policy/"
tok="pictree-check-$TS"; echo "$tok" > "$WEBROOT/.well-known/acme-challenge/$tok"
chk "証明書の更新用ファイルが http から（https転送を含めて）返る" "$(curl "${CURL_OPTS[@]}" -k -L "${R[@]}" "http://$SITE_HOST/.well-known/acme-challenge/$tok")" "$tok"
chk "証明書の更新用ファイルが https で返る" "$(curl "${CURL_OPTS[@]}" -k "${R[@]}" "https://$SITE_HOST/.well-known/acme-challenge/$tok")" "$tok"
rm -f "$WEBROOT/.well-known/acme-challenge/$tok"
[ "$BAD" = 0 ] || fail "動作確認でNGがありました"

if [ "$SKIP_CERTBOT" != 1 ]; then
  say "証明書の更新テスト（certbot renew --dry-run）"
  certbot renew --dry-run 2>&1 | tail -4
  certbot renew --dry-run >/dev/null 2>&1 || fail "証明書の更新テスト"
fi

echo
echo "=== 切り替え完了 ==="
echo "バックアップ：$BACKUP"
echo "元に戻すとき： sudo bash rollback.sh $BACKUP"
echo "WordPress・PHP・MariaDBはまだ動いています。止めるのは翌日以降、問題がないのを確かめてから（stop-wordpress.sh）。"
