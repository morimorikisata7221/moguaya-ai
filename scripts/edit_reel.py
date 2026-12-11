#!/usr/bin/env python3
"""Geminiで生成したクリップ（2〜4本）を、Instagramリール用の約20秒ループ動画にまとめる。

処理：
  1. 各クリップを 1080x1920・30fps・48kHzステレオにそろえる（縦長でなければ中央を切り出す）
  2. 必要なら各クリップを切り詰める（--trim）
  3. クリップ同士を短いクロスフェードでつなぐ
  4. 末尾を冒頭へクロスフェードさせ、繰り返し再生で継ぎ目が見えないループにする
  5. 音量を -14 LUFS 前後（トゥルーピーク -1.5 dBTP）にそろえる（2パス loudnorm）
  6. 左上に小さくAI表記を焼き込む（右上は髪リボンに重なるため）

使い方:
  python3 scripts/edit_reel.py --id 20261210_chicken_nanban A.mp4 B.mp4 C.mp4
  python3 scripts/edit_reel.py --id X --trim 0-8,1-8,0-4.5 A.mp4 B.mp4 C.mp4
出力: output/<id>.mp4
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

W, H, FPS, AR = 1080, 1920, 30, 48000
FONTS = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]


def run(cmd, capture=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"失敗: {' '.join(cmd[:6])} ...")
    return r.stderr if capture else None


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    has_audio = any(s["codec_type"] == "audio" for s in d["streams"])
    return float(d["format"]["duration"]), has_audio


def normalize_clip(src, dst, start, end):
    """1クリップを 1080x1920/30fps/48kHz に統一。音声が無ければ無音を足す。"""
    dur, has_audio = probe(src)
    end = min(end if end is not None else dur, dur)
    length = end - start
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
          f"fps={FPS},setsar=1,format=yuv420p")
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{start}", "-t", f"{length}", "-i", src]
    if not has_audio:
        cmd += ["-f", "lavfi", "-t", f"{length}", "-i", f"anullsrc=r={AR}:cl=stereo"]
    cmd += ["-vf", vf, "-map", "0:v:0", "-map", "0:a:0" if has_audio else "1:a:0",
            "-af", f"aresample={AR},aformat=channel_layouts=stereo",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le",
            "-shortest", dst]
    run(cmd)
    return probe(dst)[0]


def join_clips(paths, durs, xf, dst):
    """クリップ同士をクロスフェード(xf秒)でつなぐ。"""
    if len(paths) == 1:
        run(["ffmpeg", "-y", "-v", "error", "-i", paths[0], "-c", "copy", dst])
        return durs[0]
    inputs = []
    for p in paths:
        inputs += ["-i", p]
    parts, v_prev, a_prev, offset = [], "0:v", "0:a", 0.0
    for i in range(1, len(paths)):
        offset += durs[i - 1] - xf
        v_out, a_out = f"v{i}", f"a{i}"
        parts.append(f"[{v_prev}][{i}:v]xfade=transition=fade:duration={xf}:offset={offset:.3f}[{v_out}]")
        parts.append(f"[{a_prev}][{i}:a]acrossfade=d={xf}:c1=tri:c2=tri[{a_out}]")
        v_prev, a_prev = v_out, a_out
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts),
         "-map", f"[{v_prev}]", "-map", f"[{a_prev}]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", dst])
    return probe(dst)[0]


def make_loop(src, dur, lf, dst):
    """冒頭 lf 秒を末尾にクロスフェードで重ね、最後のフレーム→最初のフレームが連続するようにする。
    出力尺 = dur - lf。出力の最後は元の lf 秒地点（＝出力の最初）と同じ絵になる。"""
    if lf <= 0:
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-c", "copy", dst])
        return dur
    body_len = dur - lf
    # 同じファイルを2回入力として開く（1回目=本体 lf秒以降、2回目=冒頭 lf秒）。
    # 1入力をsplitして分けると、acrossfadeが音声を出力しないことがあるため。
    fc = (f"[0:v]setpts=PTS-STARTPTS[vb];[1:v]setpts=PTS-STARTPTS[vh];"
          f"[0:a]asetpts=PTS-STARTPTS[ab];[1:a]asetpts=PTS-STARTPTS[ah];"
          f"[vb][vh]xfade=transition=fade:duration={lf}:offset={body_len - lf:.3f}[v];"
          f"[ab][ah]acrossfade=d={lf}:c1=tri:c2=tri[a]")
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{lf}", "-i", src, "-t", f"{lf}", "-i", src,
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", dst])
    return probe(dst)[0]


def finish(src, dst, label, font, lufs):
    """2パス loudnorm で音量をそろえ、AI表記を焼き込む。"""
    target = f"I={lufs}:TP=-1.5:LRA=11"
    log = run(["ffmpeg", "-y", "-v", "info", "-i", src, "-af", f"loudnorm={target}:print_format=json",
               "-f", "null", "-"], capture=True)
    if "{" not in log:
        sys.stderr.write(log[-2000:])
        raise SystemExit("音量の測定に失敗しました")
    m = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
    af = (f"loudnorm={target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample={AR}")
    vf = "null"
    if label:
        text = label.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
        vf = (f"drawtext=fontfile='{font}':text='{text}':fontsize=34:fontcolor=white@0.92:"
              f"box=1:boxcolor=black@0.35:boxborderw=12:x=48:y=150")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", vf, "-af", af,
         "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst])


def parse_trims(s, n):
    if not s:
        return [(0.0, None)] * n
    items = s.split(",")
    if len(items) != n:
        raise SystemExit(f"--trim の数({len(items)})とクリップ数({n})が合いません")
    out = []
    for it in items:
        a, b = it.split("-")
        out.append((float(a or 0), float(b) if b else None))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--id", required=True, help="動画ID（出力ファイル名）")
    ap.add_argument("--trim", default="", help="各クリップの使用範囲 例: 0-8,0-8,0-4.5（秒、空欄は端まで）")
    ap.add_argument("--target", type=float, default=20.0, help="目標の尺（秒）。--trim が無い場合、最後のクリップを切り詰めて合わせる")
    ap.add_argument("--xfade", type=float, default=0.3, help="クリップ間のクロスフェード秒")
    ap.add_argument("--loop-fade", type=float, default=0.5, help="末尾→冒頭のループ用クロスフェード秒（0で無効）")
    ap.add_argument("--label", default="AI生成キャラクター", help="左上のAI表記（空文字で無し）")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--font", default=next((f for f in FONTS if os.path.exists(f)), ""))
    ap.add_argument("--outdir", default="output")
    a = ap.parse_args()

    if a.label and not a.font:
        raise SystemExit("日本語フォントが見つかりません。--font で指定してください")
    os.makedirs(a.outdir, exist_ok=True)
    trims = parse_trims(a.trim, len(a.clips))

    with tempfile.TemporaryDirectory() as tmp:
        if not a.trim:
            # 最後のクリップの長さを、ループ後の尺が target 秒になるように決める
            durs0 = [probe(c)[0] for c in a.clips]
            fixed = sum(durs0[:-1]) - a.xfade * (len(a.clips) - 1) - a.loop_fade
            need = a.target - fixed
            if need <= 0.5:
                print(f"注意: 最後のクリップ以外で既に{a.target}秒を超えます。--trim で調整してください")
                need = durs0[-1]
            trims[-1] = (0.0, min(need, durs0[-1]))
        norm, durs = [], []
        for i, (c, (s, e)) in enumerate(zip(a.clips, trims)):
            dst = os.path.join(tmp, f"n{i}.mov")
            durs.append(normalize_clip(c, dst, s, e))
            norm.append(dst)
        joined = os.path.join(tmp, "joined.mov")
        jdur = join_clips(norm, durs, a.xfade, joined)
        looped = os.path.join(tmp, "looped.mov")
        ldur = make_loop(joined, jdur, a.loop_fade, looped)
        out = os.path.join(a.outdir, f"{a.id}.mp4")
        finish(looped, out, a.label, a.font, a.lufs)

    final, _ = probe(out)
    print(json.dumps({"output": out, "clips": [round(d, 2) for d in durs], "joined": round(jdur, 2),
                      "duration": round(final, 2)}, ensure_ascii=False))
    print("次: python3 scripts/check_reel.py", out)


if __name__ == "__main__":
    main()
