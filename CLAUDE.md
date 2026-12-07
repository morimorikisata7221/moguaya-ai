# MOGUAYA_AI — AI大食いアイドル「もぐあや」制作・運用

AI生成キャラクター「もぐあや（あやみ）」のInstagramリールを制作・運用するプロジェクト。
ヨルナゾ（yorunazo-studio）とはデータ・設定を共有しない。仕組みだけ参考にする。

## 再開するとき（最初にこれだけ読む）
1. `PROGRESS.md` を読み、「次にやること」から再開する。
2. 必要な資料だけを開く（下の「資料の場所」）。全資料を毎回読まない。
3. 作業が終わったら `PROGRESS.md` を更新する。

## 資料の場所
| 内容 | ファイル |
|---|---|
| キャラクター設定（正） | `character/profile.md` |
| 見た目・衣装（正） | `character/visual.md`、参照画像 `character/reference/` |
| 口調・宮崎弁 | `character/voice_dialect.md` |
| 動画フォーマット・秒構成 | `prompts/format_asmr_loop.md` |
| Gemini（Veo）用の共通プロンプト | `prompts/gemini_common.md` |
| 企画一覧 | `plans/menu.json` |
| 1本ごとの制作指示 | `plans/shots/<動画ID>.md` |
| 品質評価の基準 | `quality/rubric.md`、記録は `quality/reviews/` |
| 投稿文 | `posts/<動画ID>.md` |
| 視聴データ | `analytics/data/*.csv`（自動取得） |
| 改善履歴 | `history/CHANGELOG.md` |

## 固定ルール
- **動画の最低条件（2026-12-07 ユーザー指定）**：
  1. 料理は量がたくさんあること（大皿に山盛り・何個も並ぶ。少量・1皿に数個は不可）。
  2. 一口で食べられるものは一口で丸ごと食べる（かじりかけを戻さない、半分ずつ食べない）。
  この2つを満たさない動画は点数にかかわらず作り直し。
- Geminiは参照画像（写真風の顔）のアップロードを「実在の公人」として断るため、参照画像はアップロードせず文章だけで生成する（`prompts/gemini_common.md`）。
- キャラクターの正はプロフィール画像 `character/reference/profile_sheet.png`。顔・髪型・衣装・体型を勝手に変えない。
- 動画生成はユーザーがGeminiアプリ（月額プラン）で手動で行う。Claudeはプロンプト作成・編集・評価を担当する。
- 宮崎弁のセリフは候補を出し、ユーザー（宮崎県在住）の確認を経てから使う。
- 品質評価は `quality/rubric.md` の100点満点。合格85点以上。確認していない項目は推測で採点せず「未確認」とする。
- 修正のための再生成は1本につき最大2回。超えたらユーザーに判断を仰ぐ。
- AI生成キャラクターであることを投稿とプロフィールで明示する。実在人物・実際の飲食体験と誤認させない。
- 投稿・外部公開・有料APIの利用は、必ず事前にユーザーの承認を得る。投稿はユーザーが行う。

## 禁止事項
- 危険な早食い・過食を視聴者に勧める表現
- 長い自己紹介・長いセリフ、食べ物が小さく映る冒頭、食べ物が突然消える演出、過度に不快な咀嚼表現
- キャラクターの別人化、実在の店名・ブランド・人物を無断で使うこと
- ヨルナゾのリポジトリ・シート・Driveへの変更
- 使用量制限を回避するための不適切な手段

## 作業手順（1本あたり）
1. 企画：`plans/menu.json` から1品選び、`plans/shots/<動画ID>.md` に制作指示を書く（`python3 scripts/new_shot.py <料理ID>` で雛形）。
2. 生成：ユーザーが制作指示のプロンプトでGeminiアプリから3クリップ生成し、Driveの `MOGUAYA_AI/生成素材/<動画ID>/` に置く（フォルダの場所は `PROGRESS.md`）。
3. 編集：`python3 scripts/edit_reel.py --id <動画ID> clip1.mp4 clip2.mp4 clip3.mp4`（9:16化・つなぎ・ループ・音量・AI表記）。
4. 評価：`python3 scripts/check_reel.py output/<動画ID>.mp4` で自動計測＋フレーム書き出し→目視で採点し `quality/reviews/<動画ID>.md` に記録。
5. 投稿文：`posts/<動画ID>.md` に作成。ユーザーが投稿。
6. 分析：`analytics/data/` の数値を見て `history/CHANGELOG.md` に改善点を記録。

## 技術メモ
- Python 3 ＋ FFmpeg。動画・音声ファイル（mp4/mov/wav/mp3）はGitに入れない（Driveに置く）。
- Instagramの数値取得は `automation/fetch_instagram.py`（GitHub Actions、Secret `IG_ACCESS_TOKEN`）。
