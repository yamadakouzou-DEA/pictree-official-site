import re, sys
src = open("/tmp/proto2/business.html", encoding="utf-8").read()
head = src[:src.index("<body")]
style_end = head
icons = re.findall(r'<a class="use" href="#"><span class="ic">(<svg.*?</svg>)</span>', src, flags=re.S)
assert len(icons) >= 5, len(icons)
IC = {"infra": icons[0], "bosai": icons[1], "kanko": icons[2], "store": icons[3], "health": icons[4]}
# head: robots・タイトル・説明・OGP
head = head.replace('<meta name="robots" content="noindex, nofollow">\n', '')
head = re.sub(r"<title>.*?</title>", "<title>法人・自治体の方へ｜ピクトレ</title>", head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="ピクトレは、街の設備を見つけて撮る位置情報ゲーム。企業の防災訓練や健康づくり、自治体の防災、店舗の集客、観光まで、一つの仕組みで使えます。">', head, count=1)
og = '''<link rel="canonical" href="https://pictree.greenwaygrid.global/business/">
<link rel="icon" href="/assets/favicon.ico">
<meta property="og:type" content="website">
<meta property="og:title" content="法人・自治体の方へ｜ピクトレ">
<meta property="og:description" content="企業の防災訓練や健康づくり、自治体の防災、店舗の集客、観光まで。市民が歩いて撮る、ピクトレの使い道。">
<meta property="og:image" content="https://pictree.greenwaygrid.global/assets/chara-gs-6s_202607191501.png">
<meta property="og:url" content="https://pictree.greenwaygrid.global/business/">
<meta name="twitter:card" content="summary_large_image">
'''
head = head.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', og + '<link rel="preconnect" href="https://fonts.googleapis.com">', 1)
extra_css = """
.prod{display:grid;grid-template-columns:1.1fr 1fr;gap:28px;align-items:start}
.prod .gets{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:14px 0 0;padding:0;list-style:none}
.prod .gets li{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:10px 14px;font-weight:700;color:var(--navy)}
.types{display:grid;gap:12px}
.types div{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:14px 18px;box-shadow:0 3px 0 var(--navy)}
.types b{display:block;color:var(--navy);margin-bottom:4px}
.who-nums{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.who-nums div{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;text-align:center}
.who-nums b{display:block;font-family:var(--fnum);font-size:26px;color:var(--navy)}
.who-nums span{font-size:13px;color:var(--ink2)}
.cases{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.case{display:block;background:#fff;border:2px solid var(--navy);border-radius:14px;padding:16px 18px;box-shadow:0 3px 0 var(--navy);color:var(--ink);text-decoration:none}
.case small{display:inline-block;background:var(--yellow);color:var(--navy);font-weight:700;border-radius:999px;padding:0 10px;font-size:12px;margin-bottom:6px}
.case b{display:block;color:var(--navy);margin-bottom:4px}
.case span{font-size:14px;color:var(--ink2)}
.partner-note{margin-top:16px;font-size:14px;color:var(--ink2)}
.contact-box{background:#fff;border:2px solid var(--navy);border-radius:16px;box-shadow:0 6px 0 var(--navy);padding:28px;display:grid;gap:12px;text-align:center}
.contact-box .btn{justify-self:center}
@media (max-width:860px){.prod{grid-template-columns:1fr}.who-nums{grid-template-columns:repeat(2,1fr)}.cases{grid-template-columns:1fr}.prod .gets{grid-template-columns:1fr 1fr}}
"""
head = head.replace("</style>", extra_css + "</style>", 1)

FORM = "https://docs.google.com/forms/d/1v3CloITJaE7-5smuYtL0rvSIW-S9OD7M3WBgQigHuAQ/viewform"
VOICE = "https://bousai.pictree.jp/voice/"
body = f'''<body>
<header><div class="wrap nav">
 <a class='logo' href='/'><img src="/assets/logo.png" alt="ピクトレ"><span>法人・自治体の方へ</span></a>
 <ul><li><a href="#about">ピクトレとは</a></li><li><a href="#uses">使い道</a></li><li><a href="#machiaruki">防災まち歩き</a></li><li><a href="#cases">事例</a></li><li><a href="#data">データとプライバシー</a></li></ul>
 <a class='play' href='/'>プレイヤーの方へ</a>
 <a class="contactbtn" href="{FORM}" target="_blank" rel="noopener">資料請求・ご相談</a>
</div></header>

<section class="hero"><div class="wrap">
 <div>
  <h1>市民の力で、<br>街を動かす。<span class="small">歩いて、見つけて、撮る。その一歩が、地域の防災と元気につながります。</span></h1>
  <p class="lead">ピクトレは、街の設備を見つけて撮る位置情報ゲームです。企業の防災訓練や健康づくり、自治体の防災、店舗の集客、観光まで、一つの仕組みで使えます。</p>
  <div class="cta"><a class="btn" href="{FORM}" target="_blank" rel="noopener">資料請求・ご相談はこちら</a><a class="btn ghost" href="#uses">使い道を見る</a></div>
 </div>
 <div class="diagram" aria-label="ピクトレの使い道">
  <div class="row"><div class="lab y">参加する人</div><div class="cells flow"><span>歩く</span><span>見つける</span><span>撮る</span><span>訪れる</span></div></div>
  <div class="row"><div class="lab">共通の仕組み</div><div class="cells flow"><span>ミッション</span><span>位置・日時つきの記録</span><span>写真の確認</span><span>結果のご報告</span></div></div>
  <div class="row"><div class="lab g">使い道</div><div class="cells"><span>防災</span><span>健康・まちづくり</span><span>店舗の集客</span><span>観光・関係人口</span><span>インフラ</span></div></div>
  <div class="cap">記録の扱いは、ミッションごとの説明・利用目的・同意・契約で定める範囲に限ります</div>
 </div>
</div></section>

<section id="about" class="statband"><div class="wrap">
 <h2 style="color:#fff;margin:0 0 18px"><span class="hl">ピクトレとは</span></h2>
 <div class="stats">
  <div class="stat"><b>17<small>万人</small></b><span>ピクトレの登録者（累計）</span></div>
  <div class="stat"><b>167<small>万件</small></b><span>防災設備の発見と避難訓練の記録（全国1,059市区町村・防災チャンピオンシップ2026）</span></div>
  <div class="stat"><b>2024<small>年〜</small></b><span>東京電力との合弁会社が運営</span></div>
 </div>
 <p class="asof">登録者数は2026年12月15日時点。防災の記録は「ピクトレ防災チャンピオンシップ2026」（2026年8月1日〜11月30日、全47都道府県）の確定値。ピクトレは、東京電力との合弁会社 Growth Ring Grid Pte. Ltd. が2024年から運営しています。2024年度グッドデザイン賞受賞。</p>
</div></section>

<section id="players" class="tint"><div class="wrap">
 <h2><span class="hl">遊んでいるのは、働き盛りの地域の生活者</span></h2>
 <p class="lead">いちばん遊んでいるのは40〜50代の会社員です。御社の社員の皆さんと同じ層なので、社内の防災訓練や健康づくりに無理なく乗せられます。</p>
 <div class="who-nums">
  <div><b>68%</b><span>40〜50代</span></div>
  <div><b>54%</b><span>会社員・団体職員</span></div>
  <div><b>7割</b><span>地域活動に前向き（参加中・参加したい）</span></div>
  <div><b>56%</b><span>住まい以外に応援したい街がある</span></div>
 </div>
 <p class="ph-note">防災チャンピオンシップ2026 参加者アンケートより。</p>
</div></section>

<section id="uses"><div class="wrap">
 <h2><span class="hl">使い道</span></h2>
 <p class="lead">同じ仕組みで、いろいろな目的に使えます。対象と期間を決めれば、参加者が歩いて記録を集めます。</p>
 <div class="uses">
  <a class="use" href="#machiaruki"><span class="ic">{IC["bosai"]}</span><h3>防災</h3><p>企業の防災まち歩き、自治体の防災。18種類の防災設備を見つける「発見」と、その場所まで歩く「避難訓練」。防災チャンピオンシップ2026では167万件の記録が集まりました</p><small class="s-live">提供中</small></a>
  <a class="use" href="#cases"><span class="ic">{IC["health"]}</span><h3>健康・まちづくり</h3><p>歩くことが、そのまま健康づくりに。健康ポイントに、防災と地域の担い手づくりを足せます。参加者の7割が地域活動に前向きです</p><small class="s-live">提供中</small></a>
  <a class="use" href="#cases"><span class="ic">{IC["store"]}</span><h3>店舗の集客・来店促進</h3><p>お店をミッションの目的地に。来店して撮影すると特典が当たる仕組みで、足を運ぶきっかけをつくります。釣船茶屋ざうおの店舗ミッションで実施中</p><small class="s-live">提供中</small></a>
  <a class="use" href="#cases"><span class="ic">{IC["kanko"]}</span><h3>観光・関係人口</h3><p>人を街に動かす。協賛ミッションで、観光地や地域の見どころへの来訪を後押しします。参加者の過半数が、住まい以外に応援したい街を挙げています</p><small class="s-live">提供中</small></a>
  <a class="use" href="#cases"><span class="ic">{IC["infra"]}</span><h3>インフラ｜インフラの民主化</h3><p>電力・通信会社の設備の確認に、市民が撮影した写真を活用しています。専門家だけの仕事だった「街を確かめること」を、誰でも参加できる形に（Growth Ring Grid 共同代表 鬼頭和希の言葉）</p><small class="s-live">提供中</small></a>
 </div>
</div></section>

<section id="machiaruki" class="tint"><div class="wrap">
 <h2><span class="hl">すぐ始められる「ピクトレ 防災まち歩き」</span></h2>
 <p class="lead">社員や地域の皆さんが、街の防災設備を見つけて撮り、その場所まで歩いて確かめる取り組みです。防災教育と健康づくりを、1回のイベントから始められます。</p>
 <div class="prod">
  <div>
   <h3 style="margin:0">付いてくるもの</h3>
   <ul class="gets"><li>隊員証</li><li>感謝状</li><li>ステッカー</li><li>参加者の保険</li><li>結果ページ</li><li>レポート</li><li>紹介動画</li></ul>
   <p style="margin-top:16px">料金とプランは、資料でご案内しています。自治体の方は、随意契約の範囲から設計できます。</p>
   <p><a class="btn" href="{FORM}" target="_blank" rel="noopener">資料請求・ご相談はこちら</a></p>
  </div>
  <div class="types">
   <div><b>1日の街歩き</b>当日の時間を決めて、参加者みんなで街を歩きます。例：高崎市の街歩き防災体験イベント</div>
   <div><b>エリアを決めて</b>範囲と期間を決めて、エリアの防災設備を集めます。例：新潟市「にいがた2km防災実証」</div>
   <div><b>社内・団体の対抗</b>部署やチームで記録を競います。例：損害保険会社の社内での取り組み</div>
  </div>
 </div>
 <p class="partner-note">地域の放送局・新聞社などのパートナーと一緒にご提案しています。</p>
</div></section>

<section id="cases"><div class="wrap">
 <h2><span class="hl">事例</span></h2>
 <div class="cases">
  <a class="case" href="{VOICE}" target="_blank" rel="noopener"><small>防災・1日の街歩き</small><b>高崎市の街歩き防災体験イベント</b><span>29人全員が記録し、1時間15分で258件。うち120件は、それまで誰も記録していなかった設備でした（参加者の声 vol.2）</span></a>
  <a class="case" href="{VOICE}" target="_blank" rel="noopener"><small>防災・エリア指定</small><b>三井住友海上・あいおいニッセイ同和損保（にいがた2km）</b><span>9日間で100件を記録した社員も。新潟市「にいがた2km防災実証」での取り組み（参加者の声 vol.3）</span></a>
  <a class="case" href="{VOICE}" target="_blank" rel="noopener"><small>防災・学び</small><b>パナソニック・XU大学 防災学部（虎ノ門）</b><span>街の防災設備を歩いて見つける学びの場として（参加者の声 vol.4）</span></a>
  <a class="case" href="{VOICE}" target="_blank" rel="noopener"><small>防災・地域企業</small><b>株式会社みんぷろ（高知市）</b><span>地域の企業として、高知の防災の取り組みに参加（参加者の声 vol.1）</span></a>
  <a class="case" href="/news/8454/"><small>店舗の集客</small><b>釣船茶屋ざうお</b><span>「ニッポン食育ゲームグランプリ」の店舗ミッション。釣って、食べて、撮る</span></a>
  <div class="case"><small>インフラ・自治体</small><b>さいたま市・新潟市・電力・通信会社</b><span>さいたま市の商店街の街路灯、新潟市のカーブミラー、NTT-ME・NTTフィールドテクノとの設備の撮影など</span></div>
 </div>
</div></section>

<section id="data" class="tint"><div class="wrap">
 <h2><span class="hl">データとプライバシー</span></h2>
 <p class="lead">ミッションでは、写真、撮影地点、日時、回答内容などを取得します。参加前に、利用目的、提供先、提供する情報を確認できます。</p>
 <div class="flow">
  <div><b>何を取得するか</b>写真、位置、日時、回答、参加の履歴</div>
  <div><b>何に使うか</b>設備の確認、来訪の計測、結果のご報告など、目的ごとに説明します</div>
  <div><b>誰に何を渡すか</b>画像・個別の記録・集計結果の提供形式と、提供先を明示します</div>
  <div><b>どう守るか</b>人物・表札・ナンバーの写り込みは確認の段階で除外します</div>
 </div>
</div></section>

<section id="contact"><div class="wrap">
 <div class="contact-box">
  <h2 style="margin:0"><span class="hl">資料請求・ご相談</span></h2>
  <p style="margin:0">ご関心のある使い道をお選びください。地域・時期・規模は「未定」で構いません。</p>
  <a class="btn" href="{FORM}" target="_blank" rel="noopener">資料請求・ご相談はこちら</a>
  <p class="ph-note" style="margin:0">プレイヤーの方のお問い合わせは<a href="/form/">こちら</a></p>
 </div>
</div></section>

<footer><div class="wrap">
 <div class="cols">
  <div><img src="/assets/logo.png" alt="ピクトレ" style="height:30px"><p style="margin-top:8px">市民の力で、街を動かす。</p></div>
  <div><b>サービス</b><ul><li><a href="#uses">使い道</a></li><li><a href="#machiaruki">防災まち歩き</a></li><li><a href="#cases">事例</a></li><li><a href="https://bousai.pictree.jp/" target="_blank" rel="noopener">防災チャンピオンシップ</a></li></ul></div>
  <div><b>ご案内</b><ul><li><a href="#data">データとプライバシー</a></li><li><a href="/news/">ニュース</a></li><li><a href="/">プレイヤーの方へ</a></li><li><a href="{FORM}" target="_blank" rel="noopener">資料請求・ご相談</a></li></ul></div>
  <div><b>規約</b><ul><li><a href="/terms-of-use/">利用規約</a></li><li><a href="/policy/">プライバシーポリシー</a></li><li><a href="/payment-services-act/">資金決済法に基づく表示</a></li><li><a href="/terms/">特定商取引法に基づく表示</a></li></ul></div>
 </div>
 <p class="copy">© Growth Ring Grid Pte. Ltd.</p>
</div></footer>
</body>
</html>
'''
html_ = head + body
html_ = html_.replace('src="../assets/', 'src="/assets/').replace("url(../assets/", "url(/assets/")
for bad in ["点検", "——", "16万", "報酬", "数十万"]:
    if bad in re.sub(r"<style.*?</style>", "", html_, flags=re.S):
        print("LEFT:", bad)
import os
os.makedirs("/home/claude/pictree-official-site/site/business", exist_ok=True)
open("/home/claude/pictree-official-site/site/business/index.html", "w", encoding="utf-8").write(html_)
print("ok", len(icons))
