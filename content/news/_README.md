# お知らせ（ニュース・シーズン・イベント）の書き方

1. `python3 tools/news/new.py "タイトル" --date 2026-12-25` → `content/news/<番号>.md` ができる（番号は10001から）
2. 本文をMarkdownで書く。画像は `content/news/img/<番号>/` に置き、本文に `![説明](img/ファイル名.jpg)`。一番上の大きな画像は `hero: ファイル名.jpg`
3. `python3 tools/news/build.py` → ページ・ニュース一覧・トップの最新3件・サイトマップが更新される
4. 作業用ブランチにコミットしてプルリクエスト → Netlifyのプレビューで確認 → 承認者がmainへマージすると公開

- シーズン・イベントは `--type season` / `--type event`
- 公開済みの記事を直すときは、同じmdを直して build.py を実行し直す
- 旧WordPress時代のお知らせ（番号10000以下）は、mdがない。直す場合は山田に相談
