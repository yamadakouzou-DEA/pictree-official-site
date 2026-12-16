"""/business/ 構成v2（GPT助言を反映、画像はプレースホルダー）。1回だけ実行する前提。"""
import re,sys
P='site/business/index.html'
s=open(P,encoding='utf-8').read()
if 'class="ph' in s and 'ph-box' in s: print('already');sys.exit()
CAM='<svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/></svg>'
IMG='<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/></svg>'
MAP='<svg viewBox="0 0 24 24"><path d="M3 6.5l6-3 6 3 6-3v14l-6 3-6-3-6 3z"/><path d="M9 3.5v14M15 6.5v14"/></svg>'
PHONE='<svg viewBox="0 0 24 24"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>'
def ph(title,note='',ar='4/3',kind='photo',cls=''):
  ic={'photo':CAM,'img':IMG,'map':MAP,'phone':PHONE}[kind]
  n=f'<span>{note}</span>' if note else ''
  return f'<figure class="ph {cls}" style="--ar:{ar}"><div class="ph-box">{ic}<b>{title}</b>{n}</div></figure>'
def cut(a_marker,b_marker,new,start=0):
  global s
  a=s.index(a_marker,start);b=s.index(b_marker,a)+len(b_marker);s=s[:a]+new+s[b:]

# 1) hero: 右側の図 → 実写プレースホルダー
a=s.index(' <div class="diagram"');b=s.index('</div>\n</div></section>',a)
s=s[:a]+' '+ph('写真：防災設備をスマホで撮る人（実写）','人・縦持ちのスマホ・消火栓や消火器BOXが同じ画角に入るカット。候補：虎ノ門XU取材（参加者の声 vol.4）／社内の公開許諾済み素材','4/3','photo','hero-ph')+'\n'+s[b:]

# 2) ピクトレとは の直下：新潟 Before/After
niigata='''
<section id="niigata" class="nba"><div class="wrap">
 <div class="ba-head">
  <p class="k">街に残ったもの：新潟市「にいがた2km防災実証」</p>
  <p class="ba-num"><span>4週間で、地図に記録された防災設備が</span><b>133<small>か所</small></b><i aria-hidden="true">→</i><b class="after">570<small>か所</small></b></p>
  <p class="ba-sub">2026年11月1日〜29日、新潟駅〜万代〜古町の軸線から500mの範囲。4週間の記録は2,741件。</p>
 </div>
 <div class="ba-maps">
  <div><em>Before（開始時）</em>'''+ph('地図：開始時の防災設備（133か所）','配信用スライド#19の新潟素材。After と同じ縮尺・同じ範囲','4/3','map')+'''</div>
  <div><em class="after">After（4週間後）</em>'''+ph('地図：4週間後の防災設備（570か所）','Before と同じ縮尺・同じ範囲','4/3','map')+'''</div>
 </div>
 <p class="asof">出典：ピクトレ防災チャンピオンシップ2026 公式結果。全国では1,059市区町村で167万件の記録（記録数）。</p>
</div></section>
'''
i=s.index('<section id="players"');s=s[:i]+niigata.lstrip('\n')+s[i:]

# 3) しくみ（参加者3画面＋主催者1）を「遊んでいる人」の後に
how='''<section id="how"><div class="wrap">
 <h2><span class="hl">しくみ</span></h2>
 <p class="lead">参加する人はアプリで探して、撮って、確かめる。主催者の手元には、地図とレポートが残ります。</p>
 <ol class="how4">
  <li><span class="who">参加する人</span>'''+ph('アプリ画面：地図で探す','操作箇所に寄ったカット','9/16','phone')+'''<b>地図で探す</b><p>アプリの地図に、撮る対象がピンで出ます。</p></li>
  <li><span class="who">参加する人</span>'''+ph('アプリ画面：設備を撮る','撮影ガイドの画面','9/16','phone')+'''<b>設備を撮る</b><p>ガイドに合わせて撮影。位置と日時が記録されます。</p></li>
  <li><span class="who">参加する人</span>'''+ph('アプリ画面：記録を確認','自分の記録・地図への反映','9/16','phone')+'''<b>記録を確認</b><p>自分の記録が地図に増えていくのが見えます。</p></li>
  <li class="org"><span class="who">主催者</span>'''+ph('納品物：地図とレポート','結果ページ・レポートの表紙や地図','9/16','img')+'''<b>地図とレポートが届く</b><p>集まった記録を、地図とレポートでご報告します。</p></li>
 </ol>
 <p class="asof">記録の扱いは、ミッションごとの説明・利用目的・同意・契約で定める範囲に限ります。</p>
</div></section>
'''
i=s.index('<section id="uses"');s=s[:i]+how+s[i:]

# 4) 使い道カードに画像
uses_ph=[('写真：消火器BOX','実写','photo'),('写真：歩く参加者','実写','photo'),('写真：ざうおの釣果・料理','ニュース8454の素材','photo'),('イラスト：街の見どころと地図ピン','活用イメージ','img'),('写真：撮影されたカーブミラー','実際の撮影写真','photo')]
a=s.index('<div class="uses">');b=s.index('</div>\n</div></section>',a);blk=s[a:b];it=iter(uses_ph)
def u(m):
  t,n,k=next(it);return m.group(1)+ph(t,n,'16/10',k,'use-ph')
blk=re.sub(r'(<a class="use"[^>]*>)',u,blk);s=s[:a]+blk+s[b:]

# 5) 防災まち歩き：付属品1枚＋3つの形に小図
s=s.replace('<h3 style="margin:0">付いてくるもの</h3>','<h3 style="margin:0">付いてくるもの</h3>\n   '+ph('写真：付属品をまとめた1枚','隊員証・ステッカー・感謝状・結果ページ・レポート。紺×黄のワッペンやカード。未確定のデザインは「制作イメージ」と表記','16/9','img','kit-ph'),1)
tps=[('小図：当日スケジュール','',),('小図：エリア地図',''),('イラスト：チーム別結果','パナソニック×大学生の斜め割りイラスト')]
a=s.index('<div class="types">');b=s.index('<p class="partner-note">',a);blk=s[a:b];it=iter(tps)
def t(m):
  ti,no=next(it);return m.group(0)+ph(ti,no,'16/7','img','type-ph')
blk=re.sub(r'<p><b>.*?</b>.*?</p>',t,blk);s=s[:a]+blk+s[b:]

# 6) 事例：先頭3件（高崎・新潟・ざうお）を大きく
a=s.index('<div class="cases">');b=s.index('</div>\n</div></section>',a)
cases='''<div class="cases">
  <a class="case big" href="https://bousai.pictree.jp/voice/" target="_blank" rel="noopener">'''+ph('写真：高崎の説明場面か設備写真','実写（参加者の声 vol.2）','16/9','photo')+'''<small>防災・1日の街歩き</small><b>高崎市の街歩き防災体験イベント</b><span>29人全員が記録し、1時間15分で258件。うち120件は、それまで誰も記録していなかった設備でした（参加者の声 vol.2）</span></a>
  <a class="case big" href="https://bousai.pictree.jp/voice/" target="_blank" rel="noopener">'''+ph('地図：新潟の133→570','上の比較地図を縮小','16/9','map')+'''<small>防災・エリア指定</small><b>新潟市「にいがた2km防災実証」</b><span>4週間で、地図に記録された防災設備が133か所から570か所に。三井住友海上・あいおいニッセイ同和損保の社員も参加し、9日間で100件を記録した方も（参加者の声 vol.3）</span></a>
  <a class="case big" href="/news/8454/">'''+ph('写真：ざうおの店内・料理','ニュース8454の素材','16/9','photo')+'''<small>店舗の集客</small><b>釣船茶屋ざうお</b><span>「ニッポン食育ゲームグランプリ」の店舗ミッションを実施。釣って、食べて、撮る</span></a>
  <a class="case" href="https://bousai.pictree.jp/voice/" target="_blank" rel="noopener"><small>防災・学び</small><b>パナソニック・XU大学 防災学部（虎ノ門）</b><span>取り組みの様子は「参加者の声」vol.4で紹介しています</span></a>
  <a class="case" href="https://bousai.pictree.jp/voice/" target="_blank" rel="noopener"><small>防災・地域企業</small><b>株式会社みんぷろ（高知市）</b><span>取り組みの様子は「参加者の声」vol.1で紹介しています</span></a>
  <div class="case"><small>インフラ・自治体</small><b>さいたま市・新潟市・電力・通信会社</b><span>さいたま市の商店街の街路灯、新潟市のカーブミラー、NTT-ME・NTTフィールドテクノとの設備の撮影など</span></div>
 '''
s=s[:a]+cases+s[b:]

# 7) データ：匿名化した記録例
i=s.index('</div>\n</div></section>',s.index('<div class="flow">',s.index('id="data"')))+len('</div>\n')
s=s[:i]+' <div class="rec">'+ph('記録例：公開用に匿名化した記録1件','写真（人物・表札・ナンバーなし）・設備の種類・日時・おおよその地点','21/9','img')+'<p>公開用に匿名化した記録の例。人物・表札・ナンバーの写り込みは除外し、地点はおおよその位置で示します。</p></div>\n'+s[i:]

# 8) ナビ
pass  # ナビは増やさない（ロゴと重なるため）

css='''
/* v2 placeholders */
.ph{margin:0;aspect-ratio:var(--ar);width:100%}
.ph-box{height:100%;border:2px dashed #9DB5D1;border-radius:14px;background:repeating-linear-gradient(135deg,#F4F8FD 0 12px,#EAF1FA 12px 24px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;padding:14px;color:var(--ink3)}
.ph-box svg{width:30px;height:30px;fill:none;stroke:#7F9BBE;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ph-box b{font-size:13px;color:var(--navy);line-height:1.45}
.ph-box span{font-size:11.5px;line-height:1.55;max-width:34em}
.hero-ph .ph-box{border-radius:20px;border-width:3px}
.hero-ph .ph-box b{font-size:16px}
.nba{padding:40px 0 64px}
.nba .k{font-weight:700;color:var(--blue2);margin:0 0 6px}
.ba-num{margin:0;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;font-family:var(--fd);color:var(--navy)}
.ba-num span{flex-basis:100%;font-weight:900;font-size:clamp(18px,2.2vw,24px)}
.ba-num b{font-family:var(--fnum);font-weight:800;font-size:clamp(48px,7vw,80px);line-height:1;color:var(--ink3)}
.ba-num b.after{color:var(--blue2)}
.ba-num b small{font-family:var(--fd);font-size:.3em;margin-left:4px}
.ba-num i{font-style:normal;font-size:clamp(28px,4vw,44px);color:var(--yellow);font-weight:900}
.ba-sub{color:var(--ink2);font-size:14px;margin:8px 0 0}
.ba-maps{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
.ba-maps em{display:inline-block;font-style:normal;font-weight:700;font-size:13px;color:var(--ink2);margin-bottom:8px}
.ba-maps em.after{color:var(--blue2)}
.how4{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:h}
.how4 li{background:#fff;border:2px solid var(--line);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:8px;position:relative}
.how4 li::before{counter-increment:h;content:counter(h);position:absolute;left:-10px;top:-10px;width:30px;height:30px;border-radius:50%;background:var(--navy);color:#fff;display:grid;place-items:center;font-family:var(--fnum);font-weight:800;font-size:14px}
.how4 .who{font-size:12px;font-weight:700;color:var(--blue2)}
.how4 .ph{max-height:300px;aspect-ratio:auto;height:300px}
.how4 b{color:var(--navy);font-size:16px}
.how4 p{margin:0;font-size:13.5px;color:var(--ink2);line-height:1.7}
.how4 li.org{background:var(--yl2);border-color:#F2D77A}
.how4 li.org::before{background:var(--yellow);color:var(--navy)}
.how4 li.org .who{color:var(--navy)}
.use .use-ph{margin:-6px 0 4px}
.use .use-ph .ph-box{padding:8px}.use .use-ph .ph-box svg{width:22px;height:22px}.use .use-ph .ph-box b{font-size:11.5px}.use .use-ph .ph-box span{font-size:10.5px}
.kit-ph{margin:12px 0 4px}
.types .type-ph{grid-column:2;margin-top:8px}
.types .type-ph .ph-box{padding:8px}.types .type-ph .ph-box svg{width:20px;height:20px}
.case.big{padding:0 0 18px}
.case.big .ph{margin-bottom:14px}.case.big .ph-box{border-radius:12px 12px 0 0;border-width:0 0 2px}
.case.big>small,.case.big>b,.case.big>span{margin-left:18px;margin-right:18px}
.case.big>b,.case.big>span{display:block}
.rec{display:grid;grid-template-columns:1.2fr 1fr;gap:20px;align-items:center;margin-top:24px}
.rec p{margin:0;font-size:14px;color:var(--ink2)}
@media(max-width:860px){.how4{grid-template-columns:1fr 1fr}.ba-maps{grid-template-columns:1fr}.rec{grid-template-columns:1fr}}
@media(max-width:520px){.how4 .ph{height:240px}}
@media(max-width:900px){.hero .wrap{gap:20px}.hero .wrap>div:first-child{display:contents}.hero h1{order:1}.hero-ph{order:2}.hero .lead{order:3;margin-top:0}.hero .cta{order:4;margin-top:4px}}
'''
s=s.replace('</style>\n</head>',css+'</style>\n</head>',1)
open(P,'w',encoding='utf-8').write(s);print('ok',s.count('class="ph '))
