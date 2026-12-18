"""防災のまなび（/learn/）を content/learn/*.md から作る。  python3 tools/learn/build.py"""
import os,re,glob,html,shutil,markdown
from PIL import Image
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import eyecatch
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE="https://pictree.greenwaygrid.global"
T=open(os.path.join(ROOT,'tools/migrate/article.html'),encoding='utf-8').read()
NAV='<li><a href="/">トップ</a></li><li><a href="/news/">ニュース</a></li><li><a href="/learn/">防災のまなび</a></li><li><a href="/business/">法人・自治体の方へ</a></li>'
FOOT=[("/terms-of-use/","利用規約"),("/policy/","プライバシーポリシー"),("/payment-services-act/","資金決済法に基づく表示"),("/terms/","特定商取引法に基づく表示"),("/faq/","よくある質問"),("/form/","お問い合わせ")]
LABEL="防災のまなび"
DISCLOSE='<p class="disclose">この記事は、ピクトレの開発・運営に関わる株式会社DEAの社員が、自身の体験や調べたことをもとに書いています。</p>'
OUTRO='<div class="learn-cta"><b>一緒に記事をつくりませんか</b><p>取り上げてほしい防災の取り組みや、記事づくりにご協力いただける企業・自治体の方は、<a href="/business/#contact">法人・自治体の方へ</a>からご連絡ください。</p></div>'
CSS='''.disclose{font-size:13px;color:var(--ink3);background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 20px}
.body h2{font-family:var(--fd);color:var(--navy);font-size:21px;margin:36px 0 10px;padding-left:12px;border-left:5px solid var(--yellow);line-height:1.45}
.body ul,.body ol{padding-left:1.4em}.body li{margin:4px 0}
.lead-p{color:var(--ink2);font-size:15px;margin:-4px 0 18px}
.learn-cta{margin-top:40px;background:#FFF7DB;border-radius:14px;padding:18px 20px}.learn-cta b{color:var(--navy);font-family:var(--fd)}.learn-cta p{margin:6px 0 0;font-size:14px}
.cards{list-style:none;padding:0;margin:8px 0 0;display:grid;gap:14px}
.cards a{display:block;background:#fff;border:2px solid var(--line);border-radius:16px;padding:18px 20px;text-decoration:none;color:var(--ink)}
.cards a:hover{border-color:var(--blue2)}
.cards time{font-size:12.5px;color:var(--ink3)}.cards b{display:block;font-family:var(--fd);color:var(--navy);font-size:19px;line-height:1.5;margin:2px 0 6px}.cards span{font-size:14px;color:var(--ink2)}
.hero-img{margin:0 0 18px}.hero-img img,.body figure img{width:100%;border-radius:14px;display:block}
.body figure{margin:22px 0}.body figcaption,.hero-img figcaption{font-size:12.5px;color:var(--ink3);margin-top:6px}
.cards a{display:grid;grid-template-columns:200px 1fr;gap:18px;align-items:center}.cards img{width:200px;aspect-ratio:1200/630;object-fit:cover;border-radius:10px;display:block}
@media(max-width:640px){.cards a{grid-template-columns:1fr}.cards img{width:100%}}
.learn-intro{color:var(--ink2);margin:0 0 18px}
'''
T=T.replace('</style>',CSS+'</style>',1)
def page(**k):
  s=T
  k.setdefault('og_image',SITE+'/assets/chara-gs-6s_202607191501.png')
  for a,b in dict(lang='ja',nav=NAV,home='/',list_url='/learn/',type_label=LABEL,back='防災のまなび一覧へ戻る',
    footer_links=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in FOOT),**k).items(): s=s.replace('{{'+a+'}}',b)
  return s
def jd(d):y,m,dd=d.split('-');return f'{y}年{int(m)}月{int(dd)}日'
def img_out(src,dst,maxw=1600):
  im=Image.open(src);im=im.convert('RGB')
  if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
  im.save(dst,quality=85,optimize=True)
ec_jobs=[]
items=[]
for f in sorted(glob.glob(os.path.join(ROOT,'content/learn/[!_]*.md'))):
  raw=open(f,encoding='utf-8').read();_,fm,body=raw.split('---',2)
  m=dict(re.findall(r'^(\w+):\s*(.*)$',fm,re.M));slug=os.path.basename(f)[:-3]
  imgdir=os.path.join(ROOT,'content/learn/img',slug);outdir=os.path.join(ROOT,'site/learn',slug);os.makedirs(outdir,exist_ok=True)
  # 本文の画像 ![説明](img/xxx.jpg "キャプション") → 同じフォルダにコピーし、figureで囲む
  def fig(mm):
    alt,src,cap=mm.group(1),mm.group(2),mm.group(3) or ''
    name=os.path.splitext(os.path.basename(src))[0]+'.jpg';img_out(os.path.join(imgdir,os.path.basename(src)),os.path.join(outdir,name))
    c=f'<figcaption>{html.escape(cap)}</figcaption>' if cap else ''
    return f'\n<figure><img src="/learn/{slug}/{name}" alt="{html.escape(alt)}" loading="lazy">{c}</figure>\n'
  body=re.sub(r'!\[([^\]]*)\]\(img/([^)\s]+)(?:\s+"([^"]*)")?\)',fig,body)
  h=markdown.markdown(body,extensions=['extra'])
  h=re.sub(r'<a href="(https?://[^"]+)"',r'<a href="\1" target="_blank" rel="noopener"',h)
  hero=next(iter(sorted(glob.glob(os.path.join(imgdir,'hero.*')))),None)
  if hero:
    img_out(hero,os.path.join(outdir,'hero.jpg'));thumb=f'/learn/{slug}/hero.jpg'
    cap=m.get('hero_credit') or ('AIで生成したイメージです' if m.get('hero_ai')=='true' else '')
    hero_html=f'<figure class="hero-img"><img src="{thumb}" alt="">'+(f'<figcaption>{html.escape(cap)}</figcaption>' if cap else '')+'</figure>'
  else:
    thumb=f'/learn/{slug}/eyecatch.png';hero_html=f'<figure class="hero-img"><img src="{thumb}" alt=""></figure>'
    ec=os.path.join(outdir,'eyecatch.png')
    if not os.path.exists(ec) or os.path.getmtime(ec)<os.path.getmtime(f): ec_jobs.append((slug,m.get('eyecatch',m['title']),m.get('chara'),m.get('icon'),ec))
  m['thumb']=thumb
  out=page(og_image=SITE+thumb,title=html.escape(m['title']),desc=html.escape(m['lead']),canonical=f'{SITE}/learn/{slug}/',date_iso=m['date'],date=jd(m['date']),
    hero='<p class="lead-p">'+html.escape(m['lead'])+'</p>'+hero_html+DISCLOSE,body=h+OUTRO)
  open(os.path.join(ROOT,'site/learn',slug,'index.html'),'w',encoding='utf-8').write(out)
  items.append((m['date'],slug,m))
eyecatch.make(ec_jobs)
items.sort(key=lambda x:(x[0],x[1]),reverse=True)
lis=''.join(f'<li><a href="/learn/{s}/"><img src="{m['thumb']}" alt="" loading="lazy"><div><time datetime="{d}">{d.replace("-",".")}</time><b>{html.escape(m["title"])}</b><span>{html.escape(m["lead"])}</span></div></a></li>' for d,s,m in items)
idx=page(title=LABEL,desc='街を歩いて気づいたこと、調べてわかった防災のこと。ピクトレの体験者の声をお届けします。',canonical=SITE+'/learn/',date_iso='',date='',hero='',
  body='<p class="learn-intro">街を歩いて気づいたこと、調べてわかった防災のこと。ピクトレの体験者の声をお届けします。</p><ul class="cards">'+lis+'</ul>'+OUTRO)
idx=idx.replace('<p class="crumb"><a href="/">ピクトレ</a> ／ <a href="/learn/">防災のまなび</a></p>','<p class="crumb"><a href="/">ピクトレ</a></p>')
idx=re.sub(r'<div class="meta">.*?</div>','',idx,count=1,flags=re.S).replace('<a class="back" href="/learn/">← 防災のまなび一覧へ戻る</a>','')
os.makedirs(os.path.join(ROOT,'site/learn'),exist_ok=True)
open(os.path.join(ROOT,'site/learn/index.html'),'w',encoding='utf-8').write(idx)
print(len(items),'articles')

# トップページの「防災のまなび」欄（新しい順に3本）
tp=os.path.join(ROOT,'site/index.html');t=open(tp,encoding='utf-8').read()
cards='<ul class="lcards">'+''.join(f'<li><a href="/learn/{s_}/"><img src="{m_["thumb"]}" alt="" loading="lazy"><b>{html.escape(m_["title"])}</b></a></li>' for d_,s_,m_ in items[:3])+'</ul>'
t=re.sub(r'<!-- learn:start -->.*?<!-- learn:end -->','<!-- learn:start -->\n'+cards+'\n<!-- learn:end -->',t,flags=re.S)
open(tp,'w',encoding='utf-8').write(t)
