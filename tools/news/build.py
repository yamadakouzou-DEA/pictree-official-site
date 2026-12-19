"""content/news/*.md からお知らせページを作り、一覧・トップの最新3件・サイトマップを更新する。
使い方: python3 tools/news/build.py      （日本語のお知らせ・シーズン・イベントに対応）"""
import glob, html, json, os, re, sys, markdown
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools/migrate")); import gen
SITE = gen.SITE; OUTDIR = os.path.join(ROOT, "site")
IDX = os.path.join(ROOT, "tools/migrate/index.json")
LABEL = {"news": "ニュース", "season": "シーズン", "event": "イベント"}
idx = json.load(open(IDX, encoding="utf-8")); byk = {(i["type"], i["id"]): i for i in idx}

def img_out(src, dst, maxw=1600):
    im = Image.open(src).convert("RGB")
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dst, quality=85, optimize=True)

built = []
for f in sorted(glob.glob(os.path.join(ROOT, "content/news/[0-9]*.md"))):
    raw = open(f, encoding="utf-8").read(); _, fm, body = raw.split("---", 2)
    m = dict(re.findall(r"^(\w+):[ \t]*(.*)$", fm, re.M)); nid = int(m["id"]); t = m.get("type", "news")
    path = f"/{t}/{nid}/"; out = OUTDIR + path; os.makedirs(out, exist_ok=True); imgdir = os.path.join(ROOT, f"content/news/img/{nid}")
    def fig(mm):
        alt, src = mm.group(1), mm.group(2)
        if not os.path.exists(os.path.join(imgdir, os.path.basename(src))): sys.exit(f"画像が見つかりません: content/news/img/{nid}/{os.path.basename(src)}（{os.path.basename(f)}）")
        name = os.path.splitext(os.path.basename(src))[0] + ".jpg"
        img_out(os.path.join(imgdir, os.path.basename(src)), out + name); return f"![{alt}]({path}{name})"
    body = re.sub(r"!\[([^\]]*)\]\(img/([^)\s]+)\)", fig, body)
    h = markdown.markdown(body, extensions=["extra", "nl2br"])
    h = re.sub(r'<a href="(https?://(?!pictree\.greenwaygrid\.global)[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)
    hero_html, og = "", SITE + "/assets/logo.png"
    if m.get("hero", "").strip():
        if not os.path.exists(os.path.join(imgdir, m["hero"].strip())): sys.exit(f"hero の画像が見つかりません: content/news/img/{nid}/{m['hero'].strip()}")
        name = "hero.jpg"; img_out(os.path.join(imgdir, os.path.basename(m["hero"].strip())), out + name)
        hero_html = f'<img class="hero" src="{path}{name}" alt="">'; og = SITE + path + name
    y, mo, d = m["date"].split("-")
    desc = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", h)).strip()[:110]
    page = gen.TEMPLATE
    for k, v in {"lang": "ja", "title": html.escape(m["title"]), "desc": html.escape(desc), "canonical": SITE + path, "og_image": og,
                 "type_label": LABEL[t], "date_iso": m["date"], "date": f"{y}年{int(mo)}月{int(d)}日", "hero": hero_html, "body": h,
                 "list_url": f"/{t}/", "back": f"{LABEL[t]}一覧へ戻る", "home": "/", "nav": gen.NAV["ja"],
                 "footer_links": "".join(f'<li><a href="{u}">{x}</a></li>' for u, x in gen.footer_links("ja"))}.items():
        page = page.replace("{{" + k + "}}", v)
    open(out + "index.html", "w", encoding="utf-8").write(page)
    byk[(t, nid)] = {"id": nid, "type": t, "lang": "ja", "path": path, "title": m["title"], "date": m["date"]}
    built.append(path)
idx = list(byk.values()); json.dump(idx, open(IDX, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

# 一覧ページ（日本語）を作り直す：既存の一覧ページの <ul class="list"> だけ差し替える
for t in LABEL:
    p = OUTDIR + f"/{t}/index.html"; s = open(p, encoding="utf-8").read()
    rows = sorted([i for i in idx if i["lang"] == "ja" and i["type"] == t], key=lambda i: (i["date"], i["id"]), reverse=True)
    lis = "".join(f'<li><a href="{i["path"]}"><time datetime="{i["date"]}">{i["date"].replace("-", ".")}</time><span class="t">{html.escape(i["title"])}</span></a></li>' for i in rows)
    s = re.sub(r'<ul class="list">.*?</ul>', lambda _: f'<ul class="list">{lis}</ul>', s, count=1, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)

# トップのニュース（最新3件）
p = OUTDIR + "/index.html"; s = open(p, encoding="utf-8").read()
latest = sorted([i for i in idx if i["lang"] == "ja" and i["type"] == "news"], key=lambda i: (i["date"], i["id"]), reverse=True)[:3]
lis = "\n".join(f'  <li><a href="{i["path"]}"><time>{i["date"].replace("-", ".")}</time><span class="tag">お知らせ</span><span class="t">{html.escape(i["title"])}</span></a></li>' for i in latest)
s = re.sub(r'(<section id="news"><div class="wrap news">\s*<h2><span class="hl">ニュース</span></h2>\s*<ul>).*?(</ul>)', lambda mm: mm.group(1) + "\n" + lis + "\n " + mm.group(2), s, count=1, flags=re.S)
open(p, "w", encoding="utf-8").write(s)

# サイトマップ
p = OUTDIR + "/sitemap.xml"; s = open(p, encoding="utf-8").read()
for path in built:
    loc = SITE + path
    if f"<loc>{loc}</loc>" not in s:
        s = s.replace("</urlset>", f"  <url><loc>{loc}</loc></url>\n</urlset>")
open(p, "w", encoding="utf-8").write(s)
print("built:", ", ".join(built) or "(なし)")
