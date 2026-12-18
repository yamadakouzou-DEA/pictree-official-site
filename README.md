# ピクトレ公式サイト（pictree.greenwaygrid.global）

旧WordPressサイトを静的サイトに移したもの。Netlifyで公開（公開フォルダは `site/`）。

- `site/` 公開するファイル一式（記事・規約類・FAQ・フォーム・画像）。URLは旧サイトと同じ
- `site/_redirects` 旧サイトのページ送り・日英の振り分けの転送
- `site/_headers` 検索除け（noindex）。切り替え時は `/*` の2行だけ削除する（`/learn/*` は記事の確認が済むまで残す）
- `content/learn/*.md` 防災のまなびの記事の原稿。`python3 tools/learn/build.py` で `site/learn/` を作る
- `tools/migrate/` 旧WordPressから記事を取り出して変換したプログラム（記録用）
- 規約類（/terms-of-use/ ほか）は旧サイトの本文を一字一句そのまま移している。文言を変えるときは改定の手続きを経ること
