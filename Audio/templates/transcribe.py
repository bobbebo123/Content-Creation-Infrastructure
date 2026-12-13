#!/usr/bin/env python3
"""تفريغ صوت/فيديو لـ srt + txt باستخدام faster-whisper.

التثبيت:  pip install faster-whisper
الاستخدام: python transcribe.py input.mp4 --out out --lang ar --model large-v3
"""
import argparse
import pathlib

from faster_whisper import WhisperModel


def srt_time(seconds):
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    ms = int(round((seconds - int(seconds)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    p = argparse.ArgumentParser(description="تفريغ صوتي لترجمة")
    p.add_argument("input", help="ملف الصوت أو الفيديو")
    p.add_argument("--out", default="out", help="مجلد الناتج")
    p.add_argument("--model", default="large-v3")
    p.add_argument("--lang", default=None, help="كود اللغة، مثال: ar")
    p.add_argument("--device", default="auto", help="auto / cpu / cuda")
    args = p.parse_args()

    model = WhisperModel(args.model, device=args.device, compute_type="auto")
    segments, info = model.transcribe(args.input, language=args.lang, vad_filter=True)

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = pathlib.Path(args.input).stem

    srt_blocks, plain = [], []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        srt_blocks.append(f"{i}\n{srt_time(seg.start)} --> {srt_time(seg.end)}\n{text}\n")
        plain.append(text)

    (out / f"{stem}.srt").write_text("\n".join(srt_blocks), encoding="utf-8")
    (out / f"{stem}.txt").write_text("\n".join(plain) + "\n", encoding="utf-8")
    print(f"اللغة: {info.language} ({info.language_probability:.0%}) — {len(plain)} سطر")


if __name__ == "__main__":
    main()
