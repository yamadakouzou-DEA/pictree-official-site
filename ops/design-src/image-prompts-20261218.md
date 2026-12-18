# 画像生成プロンプト一式（2026-12-18）

## GPTへの共通指示（最初に1回貼る）
これから日本のWebサイト用の画像を複数お願いします。全画像に共通のルールです。
- 舞台は日本。人物は日本人
- 実写風（photorealistic）の指定があるものは、広告っぽくない自然なドキュメンタリー調。自然光
- 画像の中に読める文字・ロゴ・商品名・ナンバープレート・表札を入れない（標識や看板は形と色だけ、文字はぼかすか読めない程度に）
- 子どもの顔ははっきり写さない（後ろ姿・横向き・手元）
- スマホを持つときは必ずタテ持ち
- 指定した縦横比で、1枚ずつ出力
1枚ずつ番号を言うので、その番号の画像を作ってください。

---

## A. 法人ページ（/business/）

### A-1 冒頭の実写　4:3　→ biz-hero.jpg
Photorealistic photo, 4:3 landscape. A Japanese man in his mid-40s, smart-casual (light navy jacket, no tie), standing on a quiet residential street in Japan on a clear weekday morning. He holds a smartphone upright in portrait orientation with both hands at chest height, arms slightly extended, clearly taking a photo. Over-the-shoulder, three-quarter view from behind his right shoulder, so we see his face in partial profile and the phone screen. The phone screen shows a live camera view of a red Japanese fire hydrant marker post and a red fire extinguisher box mounted on a utility pole about 2 meters ahead; the same objects are visible in the real scene beyond the phone, slightly out of focus. Soft daylight, shallow depth of field focused on the phone and hands, documentary style, true-to-life colors. Background: low Japanese houses, narrow asphalt road, a few green plants.

### A-2 使い道「防災」　16:10　→ biz-use-bousai.jpg
Photorealistic photo, 16:10. Close-up of a red fire extinguisher box mounted on a concrete utility pole on a Japanese residential street, with a person's hand holding a smartphone upright in the foreground, the box visible on the phone's camera screen. Daylight, clean composition, no readable text.

### A-3 使い道「健康・まちづくり」　16:10　→ biz-use-kenko.jpg
Photorealistic photo, 16:10. A small group of Japanese adults in their 40s–60s in casual sportswear walking together briskly along a tree-lined neighborhood street in the morning, chatting and smiling, one of them holding a smartphone upright. Seen from a slight distance, natural light, healthy and friendly atmosphere, no readable text.

### A-4 使い道「観光・関係人口」（活用イメージ）　16:10　→ biz-use-kanko.png
Flat vector illustration, 16:10, clean modern style. A stylized map of a small Japanese town with a river, a shrine gate, a shopping street and a hill viewpoint, with several location pins in navy blue (#11385F) and bright yellow (#FFD43B) and a dotted walking route connecting them. A small cheerful traveler with a backpack holds a smartphone upright. Soft light-blue background (#EFF5FC), simple shapes, no text.

### A-5 使い道「インフラ」　16:10　→ biz-use-infra.jpg
Photorealistic photo, 16:10. An orange round convex traffic mirror (curve mirror) on a pole at a bend of a narrow Japanese residential road, photographed from a pedestrian's viewpoint, with a hand holding a smartphone upright in the lower corner. Daylight, documentary style, no readable text.

---

## B. 防災のまなび（/learn/）　すべて16:9

### B-1 親子イベントのメイン　→ learn/oyako-machiaruki-event/hero.jpg
Photorealistic photo, 16:9. A Japanese father and his elementary-school child walking on a quiet residential street on a sunny weekend morning, seen from behind at a slight angle (faces not visible). The child points excitedly at a red fire extinguisher box on a utility pole; the father holds a smartphone upright in portrait orientation. Other parent-and-child pairs are visible in the distance. Warm documentary style.

### B-2 親子イベント・白地図　→ learn/oyako-machiaruki-event/map.jpg
Photorealistic top-down photo, 16:9. Children's hands and parents' hands placing colorful round stickers and drawing marks on a large hand-drawn blank neighborhood map on a community-center table, with colored pens scattered around. No faces.

### B-3 歯みがきのメイン　→ learn/saigai-hamigaki/hero.jpg
Photorealistic still-life photo, 16:9. An emergency go-bag opened on a wooden floor, with a toothbrush, a small sake-cup-sized cup of water, a pack of sugar-free gum, a small bottle of mouthwash, tissues and a handkerchief neatly laid out next to it. Soft daylight, clean and calm, no brand names.

### B-4 行政の防災設備のメイン　→ learn/bousai-setsubi-arigatou/hero.jpg
Photorealistic photo, 16:9. A Japanese residential street corner in soft morning light, showing a red fire hydrant marker post, a fire extinguisher box on a utility pole, and a green evacuation-route sign, as an ordinary everyday scene. A parent and child walk past in the background, small and out of focus.

### B-5 お菓子・おもちゃのメイン　→ learn/okashi-omocha-bichiku/hero.jpg
Photorealistic photo, 16:9. A Japanese parent and a young child sitting on a living-room floor, choosing small snacks and small toys (cards, a soft toy, a small ball) to put into a family emergency supply box. Shot from the side and behind so faces are not clearly visible; warm, cheerful home atmosphere. No brand names on snack packages.

---

## C. AIでは作らないもの（実物を用意）
- しくみ：アプリ画面3枚（地図で探す／設備を撮る／記録を確認）＋納品物（結果ページ・レポート）→ 実機のスクリーンショット
- 防災まち歩きの付属品（隊員証・ステッカー・感謝状など）→ 実物の写真かデザインデータ
- 事例：高崎・新潟・ざうお → 実際の写真・地図（参加者の声、ニュース8454の素材）
- 匿名化した記録例 → 実際の記録から作る
- 実施の形の小図（当日スケジュール・エリア地図）→ Claude側で図を作る／対抗戦はパナソニック×大学生の既存イラスト
