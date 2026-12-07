# 作業進捗

## 現在の状態（2026-12-07）
- リポジトリ初期構成を作成（キャラクター設定・共通プロンプト・企画一覧・評価基準・編集／計測スクリプト・Instagram取得）。
- 動画生成：Geminiアプリ（月額プラン）でユーザーが手動生成。
- キャラクターの正：プロフィール画像（`character/reference/profile_sheet.png`）。

## 次にやること
1. ユーザー：宮崎弁の候補（`character/voice_dialect.md`）を確認。
2. ユーザー：テスト1本目の料理を決める（`plans/menu.json`）。
3. Claude：`plans/shots/` に制作指示を作成 → ユーザーがGeminiで3クリップ生成。
4. Claude：編集・評価（`scripts/edit_reel.py` → `scripts/check_reel.py`）。
5. ユーザー：Instagramをプロアカウント化し、`IG_ACCESS_TOKEN` をGitHubのSecretに登録。

## 未決事項
- AI生成である旨の表記の文言（案は `posts/README.md`）
- Driveの保存先フォルダ `MOGUAYA_AI` の作成（ユーザーが作るか、Claudeが作るか）
- YouTube Shorts / TikTok への展開時期
