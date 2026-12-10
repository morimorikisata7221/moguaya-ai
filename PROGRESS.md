# 作業進捗

## 現在の状態（2026-12-07）
- リポジトリ初期構成を作成（キャラクター設定・共通プロンプト・企画一覧・評価基準・編集／計測スクリプト・Instagram取得）。
- 動画生成：Geminiアプリ（月額プラン）でユーザーが手動生成。
- キャラクターの正：プロフィール画像（`character/reference/profile_sheet.png`）。
- 宮崎弁：確認済みセリフは `character/voice_dialect.md`（2026-12-07）。

## 次にやること
1. ユーザー：`plans/shots/20261207_chicken_nanban.md`（復活のチキン南蛮）のプロンプトA・B・CでGemini生成（A・B採用、Cで試作編集済み。試聴と採用判断待ち） → Drive `MOGUAYA_AI/生成素材/20261207_chicken_nanban/` に保存。
2. Claude：Driveから取得して編集（`scripts/edit_reel.py`）→ 評価（`scripts/check_reel.py` ＋ `quality/rubric.md`）→ 完成動画を Drive `MOGUAYA_AI/完成動画/` へ。
3. ユーザー：試聴でASMR・セリフを確認。合格なら `posts/20261207_chicken_nanban.md` で投稿。
4. ユーザー：Instagramをプロアカウント化し、`IG_ACCESS_TOKEN` をGitHubのSecretに登録。

## Drive
- MOGUAYA_AI：https://drive.google.com/drive/folders/12DR2Co8Gx2k-cULg85Fr5CxId9RmAg8B
  - 生成素材/ ・ 完成動画/

## 未決事項
- AI生成である旨の表記の文言（案は `posts/README.md`）
- YouTube Shorts / TikTok への展開時期
