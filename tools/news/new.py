"""新しいお知らせの原稿ファイルを作る。
使い方: python3 tools/news/new.py "タイトル" [--date 2026-12-25] [--type news|season|event]
→ content/news/<番号>.md ができる（番号は10001から順に）。本文を書いてから build.py を実行する。"""
import argparse, datetime, glob, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser(); ap.add_argument("title"); ap.add_argument("--date", default=datetime.date.today().isoformat())
ap.add_argument("--type", default="news", choices=["news", "season", "event"]); a = ap.parse_args()
ids = [i["id"] for i in json.load(open(os.path.join(ROOT, "tools/migrate/index.json"), encoding="utf-8"))]
ids += [int(re.sub(r"\D", "", os.path.basename(f)) or 0) for f in glob.glob(os.path.join(ROOT, "content/news/[0-9]*.md"))]
nid = max(max(ids) + 1, 10001)  # 新サイトで書くお知らせは10001番から（旧WordPressの番号と重ならないように）
p = os.path.join(ROOT, f"content/news/{nid}.md")
open(p, "w", encoding="utf-8").write(f"""---
id: {nid}
type: {a.type}
title: {a.title}
date: {a.date}
hero: 
---

ここに本文を書く（Markdown）。

## 見出し

- 箇条書き

画像は content/news/img/{nid}/ に置き、本文に「！[説明](img/ファイル名.jpg)」の形で書く（！は半角の!にする）。
""")
os.makedirs(os.path.join(ROOT, f"content/news/img/{nid}"), exist_ok=True)
print(p)
