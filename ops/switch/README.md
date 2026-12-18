# 切り替え手順（旧WordPress → 新サイト）

pictree.greenwaygrid.global のDNSは変えず、Lightsail上のApacheから新サイト（Netlify：pictree-official-site.netlify.app）へ中継する。

## 事前（山田・Claude側）
- 新サイトのトップ（/）・/business/・/en/ を公開済みであること（switch.sh が確認する）
- `site/_headers` の `/*` の2行（noindex）を削除して公開済みであること（`/learn/*` は残してよい）（switch.sh が確認する）
- 直前に旧WordPressのニュース差分を取り込み済みであること

## 切り替え（Lightsailのブラウザ接続で、15分ほど）
```
curl -fsSL https://raw.githubusercontent.com/yamadakouzou-DEA/pictree-official-site/main/ops/switch/switch.sh -o /tmp/switch.sh
curl -fsSL https://raw.githubusercontent.com/yamadakouzou-DEA/pictree-official-site/main/ops/switch/rollback.sh -o /tmp/rollback.sh
curl -fsSL https://raw.githubusercontent.com/yamadakouzou-DEA/pictree-official-site/main/ops/switch/stop-wordpress.sh -o /tmp/stop-wordpress.sh
sudo bash /tmp/switch.sh
```
switch.sh がやること：
1. 新サイトの応答・トップの有無・noindexが外れているかを確認（NGなら何も変えずに中止）
2. /etc/apache2 を /root/pictree-switch-backup-日時.tar.gz にバックアップ
3. 443番・80番の設定ファイルを `apache2ctl -S` で特定
4. proxy / proxy_http / ssl / headers / rewrite を有効化
5. 443番の VirtualHost に中継設定を Include（/.well-known/acme-challenge/ は中継から除外し /var/www/html から返す、ProxyPassReverse と Location の書き換えあり）。80番は acme-challenge 以外を https へ転送
6. configtest → reload
7. 動作確認（特商法・トップ・記事の表示、旧URLの転送先、http→https、acme-challenge が http/https で返るか）
8. `certbot renew --dry-run`

どこかで失敗したら自動でバックアップに戻す（失敗した設定は /etc/apache2.pictree-failed-日時 に退避）。すでに切り替え済みなら何もしない。

## 元に戻す
```
sudo bash /tmp/rollback.sh
```
（引数なしなら、切り替え前のバックアップのうち最新のものを使う。PHP・MariaDBを止めていた場合は起動し直す）

## WordPress・PHP・MariaDBの停止（翌日以降、問題がないのを確かめてから）
```
sudo bash /tmp/stop-wordpress.sh
```
データ（/var/www/html とデータベース）は消さない。

## 検証
2026-12-16、本番と同じ形（Apache 2.4・80番にcertbotのhttps転送・443番にSSL・/var/www/html にWordPressの.htaccess）の検証用サーバーで、切り替え・失敗時の自動の戻し・二重実行・切り戻し・WordPress停止・中継経由のフォーム送信を確認済み。
