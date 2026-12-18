"""記事のアイキャッチ（1200x630）を自動で作る。build.py から呼ばれる。
写真・AI画像（content/learn/img/<slug>/hero.*）がない記事だけ、キャラクター＋タイトルの絵柄で作る。"""
import os,html,hashlib
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ASSETS=os.path.join(ROOT,'site/assets')
CHARAS=['character_family.png','sd-mascot-card-r.png','chara-gs-6s_202607191501.png','chara-top-l_202607190556.png','sd-mascot-form.png','sd-mascot-card-l.png']
ICONS={
'family':'<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0M16 4.6a3.2 3.2 0 0 1 0 6.3M21 20a5.5 5.5 0 0 0-3.5-5.1"/>',
'health':'<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/>',
'setsubi':'<path d="M12 3l8 3v6c0 5-3.4 8.2-8 9-4.6-.8-8-4-8-9V6z"/><path d="M8.8 12.2l2.2 2.2 4.2-4.4"/>',
'bichiku':'<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M3 12h18M12 8v13M7.5 8C6 8 5 7 5 5.8S6 3.5 7.5 3.5C10 3.5 12 8 12 8s2-4.5 4.5-4.5C18 3.5 19 4.6 19 5.8S18 8 16.5 8"/>',
'map':'<path d="M3 6.5l6-3 6 3 6-3v14l-6 3-6-3-6 3z"/><path d="M9 3.5v14M15 6.5v14"/>',
}
TPL='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@700;900&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;font-family:"Zen Kaku Gothic New",sans-serif;
background:#EFF5FC radial-gradient(#C9DBEF 2px,transparent 2.5px) 0 0/28px 28px;position:relative}
.band{position:absolute;left:0;top:0;bottom:0;width:14px;background:linear-gradient(#3BAA4A 0 33%,#F2B61C 33% 66%,#127FEB 66%)}
.card{position:absolute;left:56px;top:56px;width:660px;height:518px;background:#fff;border:4px solid #11385F;border-radius:32px;box-shadow:0 12px 0 #11385F;padding:44px 48px;display:flex;flex-direction:column}
.pill{align-self:flex-start;display:flex;align-items:center;gap:10px;background:#FFD43B;color:#11385F;font-weight:900;font-size:24px;padding:8px 20px;border-radius:999px}
.pill svg{width:28px;height:28px;fill:none;stroke:#11385F;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
h1{margin-top:30px;white-space:nowrap;color:#11385F;font-weight:900;font-size:{{fs}}px;line-height:1.38;letter-spacing:.01em}
.logo{margin-top:auto;height:44px;width:auto;align-self:flex-start}
.chara{position:absolute;right:20px;bottom:30px;width:470px;height:470px;display:flex;align-items:flex-end;justify-content:center}
.chara::before{content:"";position:absolute;width:400px;height:400px;border-radius:50%;background:#fff;opacity:.9;bottom:30px}
.chara img{position:relative;max-width:100%;max-height:100%;object-fit:contain}
</style></head><body><div class="band"></div>
<div class="card"><div class="pill"><svg viewBox="0 0 24 24">{{icon}}</svg>防災のまなび</div><h1>{{title}}</h1><img class="logo" src="file://{{assets}}/logo.png"></div>
<div class="chara"><img src="file://{{assets}}/{{chara}}"></div>
</body></html>'''
def make(jobs):
  """jobs: [(slug,title,chara or None,icon or None,outpath)]"""
  if not jobs: return
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':630})
    for slug,title,chara,icon,out in jobs:
      chara=chara or CHARAS[int(hashlib.md5(slug.encode()).hexdigest(),16)%len(CHARAS)]
      # 改行：「|」で明示。なければ最初の「、」の後で折る
      t=title if '|' in title else (title.replace('、','、|',1) if len(title)>14 else title)
      lines=t.split('|');n=max(len(x) for x in lines)
      tt='<br>'.join(html.escape(x) for x in lines)
      fs=min(60,int(520/n))
      h=(TPL.replace('{{fs}}',str(fs)).replace('{{title}}',tt).replace('{{assets}}',ASSETS)
          .replace('{{chara}}',chara).replace('{{icon}}',ICONS.get(icon or 'map',ICONS['map'])))
      open('/tmp/_eyecatch.html','w',encoding='utf-8').write(h);pg.goto('file:///tmp/_eyecatch.html',wait_until='networkidle');pg.wait_for_timeout(200)
      os.makedirs(os.path.dirname(out),exist_ok=True);pg.screenshot(path=out)
    b.close()
