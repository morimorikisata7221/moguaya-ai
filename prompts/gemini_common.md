# Gemini（Veo）用 共通プロンプト

Geminiアプリ（月額プラン）で手動生成する。各クリップのプロンプトは
「CHARACTER ＋ STYLE ＋ そのクリップのSCENE ＋ AVOID」をつなげて貼る。
`scripts/new_shot.py` が制作指示ファイルに自動で組み立てる。

## 生成設定（アプリで選べる範囲で）
- 縦長 9:16（選べない場合は横長で生成し、編集で中央を切り出す。その場合は料理を画面中央に置く）
- 参照画像は**アップロードしない**。写真風の顔をアップロードすると「実在の公人は描けない」と断られる（2026-12-07確認）。顔・衣装は下のCHARACTERの文章で指定する。
- 1本ずつ生成し、気に入ったものだけDriveに保存（同じクリップの再生成は最大2回）

## CHARACTER（毎回そのまま入れる）
```
An original fictional Japanese woman in her mid-20s: black chin-length bob with see-through straight bangs,
large brown eyes, dimples when smiling, fair skin, friendly gentle face, slim figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow at the chest,
a pink ribbon hair clip on one side of her head.
```

## STYLE（毎回そのまま入れる）
```
Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; she is behind the food.
A HUGE amount of food, shown by size comparison: a giant platter about 70 cm wide (much wider than her shoulders), the pile stacked as tall as her face, plus several more full platters covering the whole table.
Every bite-sized piece is eaten WHOLE in one single bite: she puts the entire piece into her mouth at once, never bites it in half.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.
```

## AVOID（毎回そのまま入れる）
```
Avoid: small portions, only a few pieces, biting a piece in half, half-eaten pieces, changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, sauce smeared on lips, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, on-screen captions of the dialogue, Japanese characters on screen, background music, any other people, celebrities.
```

## 量を出すコツ（2026-12-07 チキン南蛮で確認）
- 「huge」「mountain」だけでは普通の大皿止まりだった。**大きさを体と比べて具体的に書く**（皿の直径・肩より広い・顔の高さまで積む・テーブル一面に皿）。
- 料理の描写はSceneの先頭に置き、構図は「少し上から、皿全体と彼女の上半身が入る」と指定する。

## テンポ・つながり（2026-12-10 チキン南蛮Bで確認）
- B・Cは「前のクリップの続き」と明記し、引きの全景から始めない（毎回最初から始まるとつながりが切れる）。
- 次から次へどんどん食べる：8秒で丸ごと一口×3個が目安。
- セリフは日本語の文字で書くと画面に字幕が焼き込まれた。ローマ字＋"spoken only, no on-screen text" にしても字幕が出た（B2回目）→ **Geminiでセリフを話させると字幕が付く前提で考える**。セリフ部分は編集で切るか、別の方法を検討中。

## SCENEの書き方（クリップごと）
- A：0〜8秒。巨大な料理のアップから始まり、あやみが持ち上げて一口目。
- B：8秒。噛む・断面・湯気などの質感の寄り。咀嚼音が主役。セリフを入れるならここで一言。
- C：8秒（使うのは4秒前後）。次の一口に手を伸ばし、Aの冒頭と同じ構図で止まる。
