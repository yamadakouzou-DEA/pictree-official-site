import re, json, html, sys
src = open("/tmp/proto2/index.html", encoding="utf-8").read()
s = src
def rep(old, new, count=1):
    global s
    if old not in s:
        print("MISSING:", old[:80]); sys.exit(1)
    s = s.replace(old, new, count)

# --- KV ---
rep('<a class="logo" href="#">', '<a class="logo" href="/">')
rep('電柱、街路灯、避難所、お店——街の設備を見つけて撮るだけで、ポイントがたまり、あなたの写真が本当に点検に使われる。',
    '電柱、街路灯、避難所、お店。街の設備を見つけて撮るだけで、ポイントがたまり、あなたの写真が設備の状態の確認に使われる。')
# ライブ累計：累計撮影対象の最新値が確認できるまで出さない
rep('<div class="live" id="kv-live" aria-live="polite"></div>', '')

# --- ニッポンを数える ---
rep('日本には、確かめるものがこんなにある——電柱も、街路灯も、避難所も、お店も。', '日本には、確かめるものがこんなにある。電柱も、街路灯も、避難所も、お店も。')
rep('partner:"電力・通信会社と連携",mission:"電柱点検シーズン（関東4地域・〜2027/1/20）",cta:"電柱を撮りに行く"',
    'partner:"電力・通信会社と連携",mission:"開催中の電柱のシーズン（ニュースでご案内）",cta:"電柱を撮りに行く"')
rep('basis:"消防水利の設置数からの概算（◆要確認）",key:"pop",conf:"est",shoot:"ok",partner:"防災チャンピオンシップ",mission:"ピクトレ防災チャンピオンシップ2026（〜11/30）",cta:"防災設備を点検しに行く"',
    'basis:"消防水利の設置数からの概算",key:"pop",conf:"est",shoot:"ok",partner:"ピクトレ 防災まち歩き",mission:"防災まち歩き（2026/12/1〜2027/3/31）",cta:"防災設備を見つけに行く"')
s = re.sub(r'\s*"大阪王将":\{[^}]*\},', '', s, count=1)
if "大阪王将" in s: print("MISSING: 大阪王将 removal"); sys.exit(1)

# --- ミッション（12/16時点で開催中のもの。期間が確認できたものだけ日付を出す） ---
missions = '''<div class="missions">
  <a class="mi" href="/news/8596/"><div class="ph" style="background-image:url(assets/bn-bosai.png)"><span>全国</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>2026/12/1〜2027/3/31</span></div><h3>防災まち歩き</h3><p>防災設備を見つける「発見編」と、見つけた場所まで歩く「避難訓練編」。あなたの会社・地域でも、防災まち歩きを開けます（<a href="/business/#machiaruki">法人・自治体の方へ</a>）</p></div></a>
  <a class="mi" href="/news/8591/"><div class="ph" style="background-image:url(assets/bn-hokkaido.png)"><span>沖縄</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>2026/12/12〜</span></div><h3>沖縄まるごと電柱フォトハント2026-2027</h3><p>沖縄全土の電柱を撮影。グループ対抗戦あり</p></div></a>
  <a class="mi" href="/news/8746/"><div class="ph" style="background-image:url(assets/bn-regular.png)"><span>東京</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>詳細はお知らせで</span></div><h3>東京メトロ みんなで駅みまもり！③</h3><p>駅の照明・看板を撮影</p></div></a>
  <a class="mi" href="/news/8658/"><div class="ph" style="background-image:url(assets/bn-tsurutsuta.png)"><span>新潟</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>詳細はお知らせで</span></div><h3>にいがた みんなでバス停みまもり！</h3><p>昼と夜のバス停を撮影</p></div></a>
  <a class="mi" href="/news/8663/"><div class="ph" style="background-image:url(assets/bn-saitama.png)"><span>東日本</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>詳細はお知らせで</span></div><h3>NTT ME 報酬アゲアゲ↑↑イベント 冬の陣 26/27</h3><p>通信の設備を撮影。おかえりなさい・友達紹介キャンペーンも</p></div></a>
  <a class="mi" href="/news/8454/"><div class="ph zauo">釣船茶屋ざうお<span>店舗</span></div><div class="bd"><div class="meta"><span class="tag">開催中</span><span>2026/11/3〜</span></div><h3>ニッポン食育ゲームグランプリ ざうお店舗ミッション</h3><p>釣って、食べて、撮る。お店で撮ると宝くじ</p></div></a>
 </div>'''
s = re.sub(r'<div class="missions">.*?</div>\s*</div></section>', missions + '\n</div></section>', s, count=1, flags=re.S)
rep('<p class="lead">地域ごとに、撮る対象と期間が違います。近くのミッションから始めてみてください。</p>',
    '<p class="lead">地域ごとに、撮る対象と期間が違います。近くのミッションから始めてみてください。最新の情報は<a href="/news/">ニュース</a>でお知らせしています。</p>')

# --- 特典と上達 ---
rep('<h2><span class="hl">報酬と上達</span></h2>', '<h2><span class="hl">特典と上達</span></h2>')
rep('<div class="panel"><h3>報酬</h3><p>撮影ごとのポイント、チーム順位の報酬、お宝電柱、宝くじ。シーズンやミッションごとに条件が違います。</p><ul><li>ポイントはギフト券などに交換</li><li>週間賞・月間賞・シーズン表彰</li><li>報酬の条件は各ミッションの説明に明記</li></ul></div>',
    '<div class="panel"><h3>特典</h3><p>撮影ごとのポイント、チーム順位の特典、お宝電柱、宝くじ。シーズンやミッションごとに条件が違います。</p><ul><li>ポイントはギフト券などに交換</li><li>週間賞・月間賞・シーズンの表彰</li><li>特典の条件は各ミッションの説明に明記</li></ul></div>')
rep('難度の高い点検——電柱の根元を複数の画角で撮る、など——に招待されます。', '電柱の根元を複数の画角で撮る、などの難度の高い撮影に招待されます。')

# --- 判定ごっこ ---
rep('市民が撮った写真が、点検に「使える」か「使えない」かを判定してみましょう。', '市民が撮った写真が、設備の確認に「使える」か「使えない」かを判定してみましょう。', 2)
rep('q:"この写真は、点検に使える？"', 'q:"この写真は、設備の確認に使える？"')
rep('写り込みもありません。点検に使えます。', '写り込みもありません。設備の確認に使えます。')
rep('写真はイラストで代用しています（本物の承認済み写真に差し替え予定）。', '写真はイラストです。', 2)
# 応募フォーム（送信先がない）を外す
s, n = re.subn(r'\$\{eligible\?`<div class="fb good".*?</form></div>`:`<p style="color:var\(--ink2\)">\$\{tt\.notyet\(9-correct\)\}</p>`\}', '', s, count=1, flags=re.S)
if n != 1: print("MISSING: apply form"); sys.exit(1)
rep('${eligible?"":`<a class="pri" href="#">${tt.real}</a>`}<a href="#">${tt.play}</a>', '<a class="pri" href="#faq">${tt.play}</a>')
rep('const f=$("#apply"); if(f) f.onsubmit=e=>{e.preventDefault(); f.innerHTML=`<p style="margin:0;font-weight:700">${tt.sent}</p>`;};', '')

# --- 撮影の行き先 ---
rep('電柱の点検は、これまで専門の作業員だけの仕事でした。ピクトレでは、あなたが撮った写真が、電力・通信会社の点検データとして実際に使われています。市の街路灯も、避難所も、お店も同じ。専門家だけの仕事だった「街を確かめること」を、誰でも参加できる形に開く——私たちはそれを、インフラの民主化と呼んでいます。',
    '街の設備を確かめるのは、これまで専門の作業員だけの仕事でした。ピクトレでは、あなたが撮った写真が、電力・通信会社の設備の状態の確認に実際に使われています。市の街路灯も、避難所も、お店も同じ。専門家だけの仕事だった「街を確かめること」を、誰でも参加できる形に開く。私たちはそれを、インフラの民主化と呼んでいます。')
rep('''  <div><b>16<small>万</small></b><span>アプリ累計ダウンロード</span></div>
  <div><b>25<small>万件超</small></b><span>防災設備の点検（2026年大会）</span></div>
  <div><b>44<small>万件超</small></b><span>避難所などへのスポット訪問</span></div>
  <div><b>1,048</b><span>参加者が活動する市区町村</span></div>''',
'''  <div><b>17<small>万人</small></b><span>ピクトレの登録者（累計）</span></div>
  <div><b>167<small>万件</small></b><span>防災設備の発見と避難訓練の記録（防災チャンピオンシップ2026）</span></div>
  <div><b>1,059</b><span>防災チャンピオンシップ2026で記録があった市区町村</span></div>
  <div><b>2024<small>年〜</small></b><span>東京電力との合弁会社が運営</span></div>''')
rep('<div class="uses"><span>電力・通信会社の電柱点検</span><span>さいたま市の街路灯</span><span>新潟市のカーブミラー</span><span>鉄道の駅・車内設備</span><span>全国の防災設備</span><span>お店の調査</span></div>',
    '<div class="uses"><span>電力・通信会社の電柱</span><span>さいたま市の街路灯</span><span>新潟市のカーブミラー</span><span>鉄道の駅の設備</span><span>全国の防災設備</span><span>お店の集客</span></div>')
rep('<p class="asof">数値は2026年10月11日時点。2024年度グッドデザイン賞受賞。</p>',
    '<p class="asof">登録者数は2026年12月15日時点。防災の記録は「ピクトレ防災チャンピオンシップ2026」（2026年8月1日〜11月30日）の確定値。ピクトレは、東京電力との合弁会社 Growth Ring Grid Pte. Ltd. が2024年から運営しています。2024年度グッドデザイン賞受賞。</p>')

# --- 防災チャンピオンシップ（閉幕） ---
rep('<div class="linkrow"><div><b>ピクトレ防災チャンピオンシップ2026</b><span>全国1,741市区町村が舞台の防災の全国大会。8/1〜11/30、毎週日曜に全国ランキングを配信。結果・参加方法・協賛は大会公式サイトへ。</span></div><a class="btn" href="https://bousai.pictree.jp/" target="_blank" rel="noopener">大会公式サイトへ →</a></div>',
    '<div class="linkrow"><div><b>ピクトレ防災チャンピオンシップ2026 結果発表</b><span>全国1,059市区町村で、防災設備の発見と避難訓練の記録167万件。結果と参加者の声は大会公式サイトへ。</span></div><a class="btn" href="https://bousai.pictree.jp/" target="_blank" rel="noopener">大会公式サイトへ →</a></div>')

# --- ニュース（最新3件を自動で） ---
idx = json.load(open("/tmp/gen/index.json", encoding="utf-8"))
latest = sorted([i for i in idx if i["lang"] == "ja" and i["type"] == "news"], key=lambda i: (i["date"], i["id"]), reverse=True)[:3]
lis = "\n".join(f'  <li><a href="{i["path"]}"><time>{i["date"].replace("-", ".")}</time><span class="tag">お知らせ</span><span class="t">{html.escape(i["title"])}</span></a></li>' for i in latest)
s = re.sub(r'(<section id="news"><div class="wrap news">\s*<h2><span class="hl">ニュース</span></h2>\s*<ul>).*?(</ul>)', lambda m: m.group(1) + "\n" + lis + "\n " + m.group(2), s, count=1, flags=re.S)
rep('<a href="#" style="color:var(--blue);font-weight:700">ニュース一覧へ →</a>', '<a href="/news/" style="color:var(--blue);font-weight:700">ニュース一覧へ →</a>')

# --- アプリ ---
rep('<li>基本プレイ無料・iOS 15以降／Android 8.0以降</li>', '<li>すべての機能を無料で遊べます・iOS 15以降／Android 8.0以降</li>')
rep('<a class="faq" href="#">遊び方・FAQ</a>', '<a class="faq" href="/faq/">遊び方・FAQ</a>')

# --- 法人・自治体の方へ（小さな帯） ---
rep('<footer>', '''<section class="bizband" style="padding:20px 0;background:var(--sky)"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between"><span style="font-weight:700;color:var(--navy)">企業・自治体の防災、健康づくり、店舗の集客、観光にも使えます</span><a href="/business/" style="font-weight:700;color:var(--blue)">法人・自治体の方へ →</a></div></section>
<footer>''')

# --- フッター ---
s = re.sub(r'<div style="display:flex;gap:16px;align-items:center;margin-top:12px"><img src="assets/logo-tepco.png"[^<]*<img[^>]*><img[^>]*></div>', '', s, count=1)
if "logo-tepco" in s: print("MISSING: tepco logo removal"); sys.exit(1)
rep('<li><a href="#faq">FAQ・サポート</a></li>', '<li><a href="/faq/">FAQ・サポート</a></li>')
rep('<li><a href="#reward">報酬と上達</a></li>', '<li><a href="#reward">特典と上達</a></li>')
rep('<li><a href="#news">ニュース</a></li><li><a href=\'/business/\'>法人・自治体の方へ</a></li>', '<li><a href="/news/">ニュース</a></li><li><a href="/business/">法人・自治体の方へ</a></li><li><a href="/form/">お問い合わせ</a></li>')
rep('<li><a href="#">利用規約</a></li><li><a href="#">プライバシーポリシー</a></li><li><a href="#">資金決済法表示</a></li><li><a href="#">特定商取引法表示</a></li>',
    '<li><a href="/terms-of-use/">利用規約</a></li><li><a href="/policy/">プライバシーポリシー</a></li><li><a href="/payment-services-act/">資金決済法に基づく表示</a></li><li><a href="/terms/">特定商取引法に基づく表示</a></li>')
rep('© Growth Ring Grid inc. / Digital Entertainment Asset Pte. Ltd.', '© Growth Ring Grid Pte. Ltd.')

# 残りの点検・ダッシュ・空リンク
for bad in ["点検", "——", "スポット訪問", 'href="#"']:
    vis = re.sub(r"<script.*?</script>", "", s, flags=re.S)
    if bad in vis: print("LEFT in visible html:", bad, vis.count(bad))
open("/home/claude/pictree-official-site/site/index.html", "w", encoding="utf-8").write(s)
print("ok")
