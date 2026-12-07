# Gemini（Veo）用 共通プロンプト

Geminiアプリ（月額プラン）で手動生成する。各クリップのプロンプトは
「CHARACTER ＋ STYLE ＋ そのクリップのSCENE ＋ AVOID」をつなげて貼る。
`scripts/new_shot.py` が制作指示ファイルに自動で組み立てる。

## 生成設定（アプリで選べる範囲で）
- 縦長 9:16（選べない場合は横長で生成し、編集で中央を切り出す。その場合は料理を画面中央に置く）
- 参照画像：`character/reference/icon_miyazakigyu.png`（顔・衣装の参照）をアップロードして生成
- 1本ずつ生成し、気に入ったものだけDriveに保存（同じクリップの再生成は最大2回）

## CHARACTER（毎回そのまま入れる）
```
A 25-year-old Japanese idol girl named Ayami (the same person as in the reference image).
Black to dark-brown chin-length bob with see-through straight bangs, large brown eyes,
dimples when smiling, fair skin, neat and friendly face, slim model figure.
Outfit: white puff-sleeve top with a white round collar trimmed in pink, a large pink ribbon bow
at the chest, pink accent lines; a pink ribbon hair clip on one side of her head.
Keep her face, hairstyle and outfit exactly consistent with the reference image.
```

## STYLE（毎回そのまま入れる）
```
Vertical 9:16 food ASMR short video, photorealistic, bright soft key light, shallow depth of field,
warm appetizing color, pink-and-white cozy room background slightly blurred.
The food is the main subject and fills most of the frame; the girl is behind the food.
Audio: realistic, crisp eating ASMR sounds (crunch, sizzle, slurp as appropriate), no background music.
Natural hand and finger movement, natural chewing with closed mouth, food never disappears suddenly.
```

## AVOID（毎回そのまま入れる）
```
Avoid: changing her face or hairstyle, extra fingers, deformed hands, food vanishing or teleporting,
open-mouth messy chewing, food falling out of the mouth, text overlays, logos, brand names,
real restaurant names, subtitles, background music, any other people.
```

## SCENEの書き方（クリップごと）
- A：0〜8秒。巨大な料理のアップから始まり、あやみが持ち上げて一口目。
- B：8秒。噛む・断面・湯気などの質感の寄り。咀嚼音が主役。セリフを入れるならここで一言。
- C：8秒（使うのは4秒前後）。次の一口に手を伸ばし、Aの冒頭と同じ構図で止まる。
