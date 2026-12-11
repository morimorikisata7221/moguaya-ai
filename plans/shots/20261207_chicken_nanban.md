# 制作指示：20261207_chicken_nanban（復活のチキン南蛮）

## テーマ
活動再開の1本目。「ただいま」の気持ちを、宮崎の代表グルメ・チキン南蛮の大皿山盛りで表現する。
- 冒頭0〜2秒：画面の7割を占める大皿山盛りのチキン南蛮（タルタルたっぷり、湯気）
- 箸で取ったチキン南蛮は一口で丸ごと食べる
- セリフ：この動画では入れない（Geminiが字幕を付けるため）。「てげうめぇ〜♡」はキャプションで伝える
- 次から次へどんどん食べる（Bは8秒で丸ごと一口×3個）
- 完食感は出さず、次の一口で冒頭に戻る
- 動画内の文字はAI表記のみ（「復活」はキャプションで伝える）

## 生成の記録
- A 1回目（2026-12-07）：顔・髪・衣装はプロフィール画像とよく一致。ただし①皿の量が少なく大食い感がない ②1個を半分かじって残した → 最低条件違反で作り直し（記録：`quality/reviews/20261207_chicken_nanban_A1.md`）
- A 2回目（2026-12-07）：丸ごと一口◎、唇のソースも解消。顔・衣装も一致。ただし量はまだ普通の大皿程度 → 皿の大きさ・積む高さを体と比べて具体的に指定（記録：`quality/reviews/20261207_chicken_nanban_A2.md`）。
- A 3回目（2026-12-10）：肩幅より広い大皿＋別皿2枚で量が増加、丸ごと一口◎。山の高さは胸元まで、冒頭の料理は画面の約45％（記録：`quality/reviews/20261207_chicken_nanban_A3.md`）。作り直しは規定の2回に到達 → 2026-12-10 ユーザーが採用。Drive に A.mp4 として保存
- B 1回目（2026-12-10）：丸ごと一口◎、量もAと一致。ただし①引きの全景から始まりAと同じ流れの繰り返し ②10秒で1個だけ ③画面に「てげうめぇ〜♡」の字幕が出た → 作り直し。ユーザー指示「次から次にどんどん食べる」をBに反映（記録：`quality/reviews/20261207_chicken_nanban_B1.md`）
- B 2回目（2026-12-10）：丸ごと一口×3個を連続で◎、量◎。8.9秒以降にまた字幕「てげうめぇ〜」→ 0〜8.8秒は使用可（記録：`quality/reviews/20261207_chicken_nanban_B2.md`）。2026-12-10 ユーザーが採用（セリフなし版として0〜8.8秒を使用）。Drive に B.mp4 として保存
- C 1回目（2026-12-10）：GeminiでBを延長した20秒の動画。10〜20秒がC（丸ごと一口×2、最後にAの冒頭と同じ構図へ引く）。13〜20秒を使って試作を編集（記録：`quality/reviews/20261207_chicken_nanban.md`）

- フォーマット：`prompts/format_asmr_loop.md`（約20秒・9:16・ループ）
- 参照画像はアップロードしない（Geminiが断るため）。下のプロンプトだけで生成
- 最低条件：料理は大皿に山盛り／一口サイズは一口で丸ごと食べる（満たさなければ作り直し）
- 保存先：Drive `MOGUAYA_AI/生成素材/20261207_chicken_nanban/` に A.mp4 / B.mp4 / C.mp4
  https://drive.google.com/drive/folders/17PcrzlOjFc0SIhOEClQ-bJgrj3M345wp
- セリフ（B）：「てげうめぇ〜♡」
- 再生成は各クリップ最大2回

## 状態
- [x] 生成A（3回目を採用）  - [x] 生成B（2回目を採用・0〜8.8秒）  - [x] 生成C（Bの延長20秒版の13〜20秒を使用・採用待ち）  - [x] 編集（試作）  - [ ] 評価（試聴待ち）  - [ ] 投稿文

## クリップA（0〜8秒：冒頭インパクト→一口目）
```
An original fictional Japanese woman in her mid-20s: black chin-length bob with see-through straight bangs,
large brown eyes, dimples when smiling, fair skin, friendly gentle face, slim figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow at the chest,
a pink ribbon hair clip on one side of her head.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; she is behind the food.
A HUGE amount of food, shown by size comparison: a giant platter about 70 cm wide (much wider than her shoulders), the pile stacked as tall as her face, plus several more full platters covering the whole table.
Every bite-sized piece is eaten WHOLE in one single bite: she puts the entire piece into her mouth at once, never bites it in half.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: A giant platter about 70 cm wide, much wider than her shoulders, holding about 60 bite-sized chicken nanban pieces (crispy fried chicken glazed in sweet vinegar sauce) covered with thick chunky tartar sauce and parsley, stacked in a tall mountain as high as her face; several more full platters of the same food cover the whole table. Camera slightly above, the giant platter fills the lower 70% of the vertical frame, steam rising. She sits behind the mountain of food, eyes sparkling with surprise. She picks up one whole piece with chopsticks, lifts it toward the camera, then puts the ENTIRE piece into her mouth in one single bite and chews with her mouth closed and a happy face; the platter is still piled high. Sound: crunchy batter, creamy sauce.

Avoid: small portions, only a few pieces, biting a piece in half, half-eaten pieces, changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, sauce smeared on lips, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, on-screen captions of the dialogue, Japanese characters on screen, background music, any other people, celebrities.
```

## クリップB（8秒：次から次へ連続で食べる＋最後に一言）
```
An original fictional Japanese woman in her mid-20s: black chin-length bob with see-through straight bangs,
large brown eyes, dimples when smiling, fair skin, friendly gentle face, slim figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow at the chest,
a pink ribbon hair clip on one side of her head.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; she is behind the food.
A HUGE amount of food, shown by size comparison: a giant platter about 70 cm wide (much wider than her shoulders), the pile stacked as tall as her face, plus several more full platters covering the whole table.
Every bite-sized piece is eaten WHOLE in one single bite: she puts the entire piece into her mouth at once, never bites it in half.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: This continues directly from the previous shot with no new establishing shot: medium close-up from slightly above, her face in the upper third, the giant 70 cm platter of bite-sized chicken nanban pieces (crispy fried chicken glazed in sweet vinegar sauce) covered with thick chunky tartar sauce and parsley, still stacked high, filling the lower 60% of the frame. She eats continuously, one piece right after another with no pause: she picks up a whole piece and eats it in one single bite, chews happily with her mouth closed, then right away picks up the next whole piece and eats it in one single bite, then a third one: three whole pieces within eight seconds. The platter always stays piled high. In the last second, with her mouth empty, she smiles and says in Japanese with a soft Miyazaki accent: "Te-ge u-mee", spoken only, with no on-screen text. Sound: crisp crunchy batter, creamy sauce, very clear eating ASMR.

Avoid: small portions, only a few pieces, biting a piece in half, half-eaten pieces, changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, sauce smeared on lips, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, on-screen captions of the dialogue, Japanese characters on screen, background music, any other people, celebrities.
```

## クリップC（8秒・使うのは4〜5秒：次から次へ→冒頭と同じ構図で終わる。セリフなし）
```
An original fictional Japanese woman in her mid-20s: black chin-length bob with see-through straight bangs,
large brown eyes, dimples when smiling, fair skin, friendly gentle face, slim figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow at the chest,
a pink ribbon hair clip on one side of her head.

Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; she is behind the food.
A HUGE amount of food, shown by size comparison: a giant platter about 70 cm wide (much wider than her shoulders), the pile stacked as tall as her face, plus several more full platters covering the whole table.
Every bite-sized piece is eaten WHOLE in one single bite: she puts the entire piece into her mouth at once, never bites it in half.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.

Scene: This continues directly from the previous shot with no new establishing shot: medium close-up, the giant 70 cm platter of bite-sized chicken nanban pieces (crispy fried chicken glazed in sweet vinegar sauce) covered with thick chunky tartar sauce and parsley, still stacked high, in the lower part of the frame (it never looks finished). She keeps eating continuously: she eats one whole piece in a single bite, chews happily with her mouth closed, then right away eats another whole piece in a single bite. Then the camera gently pulls back to the opening framing: camera slightly above, the giant platter fills the lower half of the frame with more full platters of the same food in the foreground, and she looks at the mountain of food with sparkling, surprised eyes, holding her chopsticks ready for the next piece. She does not speak. Sound: crunchy batter, creamy sauce, very clear eating ASMR.

Avoid: small portions, only a few pieces, biting a piece in half, half-eaten pieces, changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, sauce smeared on lips, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, on-screen captions of the dialogue, Japanese characters on screen, background music, any other people, celebrities.
```

## 編集コマンド
`python3 scripts/edit_reel.py --id 20261207_chicken_nanban --trim 0-6,0-8.8,0-<Cの使う秒> A.mp4 B.mp4 C.mp4`（Aは咀嚼の途中で切ってBの次の一口へ。Bは字幕の前で切る。Cの長さは合計約20秒になるよう決める）
