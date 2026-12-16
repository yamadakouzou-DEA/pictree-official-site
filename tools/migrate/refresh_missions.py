"""トップの「開催中のミッション」を、旧サイトのトップのバナー欄から作り直す（切り替えまで使う）"""
import json, re, sys, html, urllib.request
sys.path.insert(0, "/home/claude/pictree-official-site/tools/migrate")
import gen
from bs4 import BeautifulSoup
gen.OUT = "/home/claude/pictree-official-site/site"
TOP = gen.OUT + "/index.html"
top = BeautifulSoup(gen.get(gen.SITE + "/"), "html.parser")
idx = {i["path"]: i for i in json.load(open("/tmp/gen/index.json", encoding="utf-8"))}
# 分かっている期間と一言（なければ出さない）
EXTRA = {
    "/news/8591/": ("2026/12/12〜", "沖縄全土の電柱を撮影。グループ対抗戦あり"),
    "/news/8454/": ("2026/11/3〜", "釣って、食べて、撮る。お店で撮ると宝くじ"),
}
cards = []
seen = set()
for a in top.find_all("a", href=True):
    img = a.find("img")
    if not img or "/wp-content/uploads/" not in img.get("src", ""): continue
    path = re.sub(r"^https?://pictree\.greenwaygrid\.global", "", a["href"])
    if not re.match(r"^/(news|event|season)/\d+/?$", path): continue
    path = path.rstrip("/") + "/"
    if path in seen: continue
    seen.add(path)
    src = gen.download_upload(img["src"])
    title = idx.get(path, {}).get("title", "")
    m = re.match(r"^[^「]*「([^」]*)」(.*)$", title)
    if m:
        rest = m.group(2)
        title = m.group(1) + ("" if rest.startswith("「") else " " + rest)
    title = re.sub(r"(開催のお知らせ|詳細|シーズン詳細.*|ミッション詳細.*|開催決定.*|＆.*)$", "", title.strip()).strip() or "ミッション"
    when, desc = EXTRA.get(path, ("詳細はお知らせで", ""))
    cards.append(f'  <a class="mi" href="{path}"><div class="ph" style="background-image:url({src})"></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>{when}</span></div><h3>{html.escape(title)}</h3>' + (f"<p>{desc}</p>" if desc else "") + "</div></a>")
machi = '  <a class="mi" href="/news/8596/"><div class="ph" style="background-image:url(/assets/bn-machiaruki.png)"></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>2026/12/1〜2027/3/31</span></div><h3>防災まち歩き</h3><p>防災設備を見つける「発見編」と、見つけた場所まで歩く「避難訓練編」</p></div></a>'
block = '<div class="missions">\n' + machi + "\n" + "\n".join(cards) + '\n </div>\n <p class="lead" style="margin-top:18px">あなたの会社・地域でも、防災まち歩きを開けます。<a href="/business/#machiaruki">法人・自治体の方へ →</a></p>'
s = open(TOP, encoding="utf-8").read()
s, n = re.subn(r'<div class="missions">.*?</div>\s*(?:<p class="lead" style="margin-top:18px">.*?</p>\s*)?</div></section>', block + "\n</div></section>", s, count=1, flags=re.S)
assert n == 1
open(TOP, "w", encoding="utf-8").write(s)
print(len(cards) + 1, "cards")
