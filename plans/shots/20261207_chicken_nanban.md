# 制作指示：20261207_chicken_nanban（復活のチキン南蛮）

## テーマ
活動再開の1本目。「ただいま」の気持ちを、宮崎の代表グルメ・巨大チキン南蛮で表現する。
- 冒頭0〜2秒：画面の7割を占める巨大チキン南蛮（タルタルたっぷり、湯気）
- セリフ（B）：「てげうめぇ〜♡」（確認済み）
- 完食感は出さず、次の一口で冒頭に戻る
- 動画内の文字はAI表記のみ（「復活」はキャプションで伝える）

- フォーマット：`prompts/format_asmr_loop.md`（約20秒・9:16・ループ）
- 参照画像：`character/reference/icon_miyazakigyu.png` をGeminiにアップロード
- 保存先：Drive `MOGUAYA_AI/生成素材/20261207_chicken_nanban/` に A.mp4 / B.mp4 / C.mp4
  https://drive.google.com/drive/folders/17PcrzlOjFc0SIhOEClQ-bJgrj3M345wp
- セリフ（B）：「てげうめぇ〜♡」
- 再生成は各クリップ最大2回

## 状態
- [ ] 生成A  - [ ] 生成B  - [ ] 生成C  - [ ] 編集  - [ ] 評価  - [ ] 投稿文

## クリップA（0〜8秒：冒頭インパクト→一口目）
```
A 25-year-old Japanese idol girl named Ayami (the same person as in the reference image).
Black to dark-brown chin-length bob with see-through straight bangs, large brown eyes,
dimples when smiling, fair skin, neat and friendly face, slim model figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow
at the chest, pink accent lines; a pink ribbon hair clip on one side of her head.
Keep her face, hairstyle and outfit exactly consistent with the reference image.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; the girl is behind the food.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: Opens on an extreme close-up of a gigantic chicken nanban with thick tartar sauce, filling about 70% of the vertical frame, steam rising. Ayami sits behind the food, eyes sparkling with surprise. She lifts one big piece toward the camera, then takes a big first bite and chews with a happy face. Sound: crunchy batter, creamy sauce.

Avoid: changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, background music, any other people.
```

## クリップB（8秒：質感と咀嚼ASMR）
```
A 25-year-old Japanese idol girl named Ayami (the same person as in the reference image).
Black to dark-brown chin-length bob with see-through straight bangs, large brown eyes,
dimples when smiling, fair skin, neat and friendly face, slim model figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow
at the chest, pink accent lines; a pink ribbon hair clip on one side of her head.
Keep her face, hairstyle and outfit exactly consistent with the reference image.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; the girl is behind the food.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: Close-up continuing the same meal of gigantic chicken nanban with thick tartar sauce. Slow push-in on the texture of the food, then Ayami chewing with her mouth closed, cheeks full, eyes closed in bliss. She says one short happy line in Japanese with a soft Miyazaki accent: "てげうめぇ〜♡" (te-ge u-mee). Sound: crisp crunchy batter, creamy sauce, very clear eating ASMR.

Avoid: changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, background music, any other people.
```

## クリップC（8秒・使うのは4秒前後：次の一口→冒頭と同じ構図）
```
A 25-year-old Japanese idol girl named Ayami (the same person as in the reference image).
Black to dark-brown chin-length bob with see-through straight bangs, large brown eyes,
dimples when smiling, fair skin, neat and friendly face, slim model figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow
at the chest, pink accent lines; a pink ribbon hair clip on one side of her head.
Keep her face, hairstyle and outfit exactly consistent with the reference image.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; the girl is behind the food.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: Same table with the gigantic chicken nanban with thick tartar sauce still piled high (it never looks finished). Ayami swallows, smiles, and reaches for the next big piece. End on the same framing as the opening: food filling the lower 70% of the frame, Ayami behind it lifting the next piece toward the camera. Sound: crunchy batter, creamy sauce.

Avoid: changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, background music, any other people.
```

## 編集コマンド
`python3 scripts/edit_reel.py --id 20261207_chicken_nanban A.mp4 B.mp4 C.mp4`
