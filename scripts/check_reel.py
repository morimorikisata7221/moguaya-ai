#!/usr/bin/env python3
"""完成動画を自動計測し、目視評価用のフレーム一覧を作る（評価の根拠集め。採点はしない）。

計測：解像度・比率・尺・fps・音量(LUFS/トゥルーピーク)・無音区間・黒フレーム・SHA-256・
      ループの継ぎ目（最後のフレームと最初のフレームの差）
出力：work/<名前>/check.json、contact.png（1秒ごとのフレーム一覧）、frames/*.png
使い方: python3 scripts/check_reel.py output/<動画ID>.mp4
"""
import hashlib
import json
import os
import re
import subprocess
import sys

from PIL import Image, ImageChops, ImageDraw, ImageStat


def ff(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args], capture_output=True, text=True).stderr


def main(path):
    name = os.path.splitext(os.path.basename(path))[0]
    out = os.path.join("work", name)
    os.makedirs(os.path.join(out, "frames"), exist_ok=True)

    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                                  capture_output=True, text=True, check=True).stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    dur = float(d["format"]["duration"])
    num, den = v["r_frame_rate"].split("/")
    r = {"file": path, "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
         "width": v["width"], "height": v["height"], "duration": round(dur, 2),
         "fps": round(int(num) / int(den), 2), "has_audio": a is not None}

    if a:
        log = ff(["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
        summ = log[log.rfind("Summary:"):]
        r["lufs"] = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
        r["true_peak_db"] = float(re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summ).group(1))
        sil = ff(["-i", path, "-af", "silencedetect=noise=-45dB:d=0.7", "-f", "null", "-"])
        r["silences"] = [(float(s), float(e)) for s, e in zip(re.findall(r"silence_start: ([\d.]+)", sil),
                                                               re.findall(r"silence_end: ([\d.]+)", sil))]
    blk = ff(["-i", path, "-vf", "blackdetect=d=0.2:pix_th=0.10", "-an", "-f", "null", "-"])
    r["black_segments"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", blk)

    # 1秒ごと＋最初/最後のフレーム
    times = [0.0, 1.0, 2.0] + [float(t) for t in range(3, int(dur) + 1)]
    times = sorted(set(t for t in times if t < dur - 0.05)) + [max(dur - 0.04, 0)]
    frames = []
    for t in times:
        fp = os.path.join(out, "frames", f"t{t:05.2f}.png")
        ff(["-y", "-ss", f"{t}", "-i", path, "-frames:v", "1", fp])
        if os.path.exists(fp):
            frames.append((t, fp))

    first, last = Image.open(frames[0][1]).convert("L"), Image.open(frames[-1][1]).convert("L")
    diff = ImageStat.Stat(ImageChops.difference(first, last)).mean[0]
    r["loop_seam_diff"] = round(diff, 1)  # 0=完全一致。目安：15以下なら継ぎ目が目立ちにくい

    # フレーム一覧（4列）
    tw, th, cols = 270, 480, 4
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, (th + 28) * rows), "white")
    dr = ImageDraw.Draw(sheet)
    for i, (t, fp) in enumerate(frames):
        im = Image.open(fp).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 28)
        sheet.paste(im, (x, y + 28))
        dr.text((x + 6, y + 6), f"{t:.2f}s", fill="black")
    sheet.save(os.path.join(out, "contact.png"))

    # 目安チェック（プラットフォームの公式要件ではなく、このプロジェクトの暫定目標）
    warn = []
    if (r["width"], r["height"]) != (1080, 1920):
        warn.append("解像度が1080x1920ではない")
    if not 17 <= dur <= 23:
        warn.append(f"尺が20秒前後ではない({dur:.1f}秒)")
    if not a:
        warn.append("音声なし")
    else:
        if not -16 <= r["lufs"] <= -12:
            warn.append(f"音量が目安(-14 LUFS前後)から外れる({r['lufs']})")
        if r["true_peak_db"] > -1.0:
            warn.append(f"ピークが高い({r['true_peak_db']} dBFS)")
        if r["silences"]:
            warn.append(f"無音区間あり {r['silences']}")
    if r["black_segments"]:
        warn.append(f"黒フレームあり {r['black_segments']}")
    if diff > 15:
        warn.append(f"ループの継ぎ目の差が大きい({diff:.1f})")
    r["warnings"] = warn
    r["contact_sheet"] = os.path.join(out, "contact.png")

    json.dump(r, open(os.path.join(out, "check.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
