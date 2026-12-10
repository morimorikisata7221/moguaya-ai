#!/usr/bin/env python3
"""企画一覧の料理IDから、1本分の制作指示（Geminiに貼るプロンプト3本つき）を作る。

使い方: python3 scripts/new_shot.py <料理ID> [日付YYYYMMDD]
出力:   plans/shots/<日付>_<料理ID>.md
"""
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def block(md, heading):
    """gemini_common.md の見出し直後のコードブロックを取り出す。"""
    m = re.search(rf"## {heading}.*?\n```\n(.*?)```", md, re.S)
    return m.group(1).strip()


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    dish_id = sys.argv[1]
    day = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().strftime("%Y%m%d")
    menu = json.load(open(os.path.join(ROOT, "plans/menu.json"), encoding="utf-8"))
    dish = next((i for i in menu["items"] if i["id"] == dish_id), None)
    if not dish:
        raise SystemExit(f"plans/menu.json に {dish_id} がありません: " + ", ".join(i["id"] for i in menu["items"]))
    common = open(os.path.join(ROOT, "prompts/gemini_common.md"), encoding="utf-8").read()
    ch, st, av = block(common, "CHARACTER"), block(common, "STYLE"), block(common, "AVOID")
    food = dish["food_en"]
    scenes = {
        "A（0〜8秒：冒頭インパクト→一口目）":
            f"Scene: A giant platter about 70 cm wide, much wider than her shoulders, holding about 60 {food}, "
            f"stacked in a tall mountain as high as her face; several more full platters of the same food cover the whole table. "
            f"Camera slightly above, the giant platter fills the lower 70% of the vertical frame, steam rising. "
            f"She sits behind the mountain of food, eyes sparkling with surprise. "
            f"She picks up one whole piece with chopsticks, lifts it toward the camera, then puts the ENTIRE piece into her mouth "
            f"in one single bite and chews with her mouth closed and a happy face; the platter is still piled high. "
            f"Sound: {dish['asmr']}.",
        "B（8秒：質感と咀嚼ASMR）":
            f"Scene: Continuing the same meal: the giant 70 cm platter of {food}, still stacked as high as her face, in the foreground. "
            f"Slow push-in on the texture of the food, then she picks up another whole piece and eats it in one single bite, "
            f"chewing with her mouth closed, cheeks full, eyes closed in bliss; after swallowing, she opens her eyes and "
            f"says one short happy line in Japanese. Sound: crisp {dish['asmr']}, very clear eating ASMR.",
        "C（8秒・使うのは4秒前後：次の一口→冒頭と同じ構図）":
            f"Scene: Same table: the giant 70 cm platter of {food} still stacked as high as her face, more full platters around (it never looks finished). "
            f"She swallows, smiles, and reaches for the next whole piece. "
            f"End on the same framing as the opening: food filling the lower 70% of the frame, "
            f"she is behind it lifting the next whole piece toward the camera. Sound: {dish['asmr']}.",
    }
    vid = f"{day}_{dish_id}"
    lines = [f"# 制作指示：{vid}（{dish['name']}）", "",
             "- フォーマット：`prompts/format_asmr_loop.md`（約20秒・9:16・ループ）",
             "- 参照画像はアップロードしない（Geminiが断るため）。下のプロンプトだけで生成",
             "- 最低条件：料理は大皿に山盛り／一口サイズは一口で丸ごと食べる（満たさなければ作り直し）",
             f"- 保存先：Drive `MOGUAYA_AI/生成素材/{vid}/` に A.mp4 / B.mp4 / C.mp4",
             "- セリフ（B）：`character/voice_dialect.md` の確認済みから1つ。未確認なら「いただきもぐもぐ♡」",
             "- 再生成は各クリップ最大2回", "",
             "## 状態", "- [ ] 生成A  - [ ] 生成B  - [ ] 生成C  - [ ] 編集  - [ ] 評価  - [ ] 投稿文", ""]
    for title, sc in scenes.items():
        lines += [f"## クリップ{title}", "```", ch, "", st, "", sc, "", av, "```", ""]
    lines += ["## 編集コマンド",
              f"`python3 scripts/edit_reel.py --id {vid} A.mp4 B.mp4 C.mp4`", ""]
    os.makedirs(os.path.join(ROOT, "plans/shots"), exist_ok=True)
    out = os.path.join(ROOT, "plans/shots", f"{vid}.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(out)


if __name__ == "__main__":
    main()
