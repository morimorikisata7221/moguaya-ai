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
            f"Scene: Opens on an extreme close-up of a {food}, filling about 70% of the vertical frame, "
            f"steam rising. Ayami sits behind the food, eyes sparkling with surprise. "
            f"She lifts one big piece toward the camera, then takes a big first bite and chews with a happy face. "
            f"Sound: {dish['asmr']}.",
        "B（8秒：質感と咀嚼ASMR）":
            f"Scene: Close-up continuing the same meal of {food}. Slow push-in on the texture of the food, "
            f"then Ayami chewing with her mouth closed, cheeks full, eyes closed in bliss. "
            f"She says one short happy line in Japanese. Sound: crisp {dish['asmr']}, very clear eating ASMR.",
        "C（8秒・使うのは4秒前後：次の一口→冒頭と同じ構図）":
            f"Scene: Same table with the {food} still piled high (it never looks finished). "
            f"Ayami swallows, smiles, and reaches for the next big piece. "
            f"End on the same framing as the opening: food filling the lower 70% of the frame, "
            f"Ayami behind it lifting the next piece toward the camera. Sound: {dish['asmr']}.",
    }
    vid = f"{day}_{dish_id}"
    lines = [f"# 制作指示：{vid}（{dish['name']}）", "",
             "- フォーマット：`prompts/format_asmr_loop.md`（約20秒・9:16・ループ）",
             "- 参照画像：`character/reference/icon_miyazakigyu.png` をGeminiにアップロード",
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
