#!/usr/bin/env python3
"""تحويل نص لصوت محليًا (بدون أي خدمة مدفوعة).

التثبيت:  pip install coqui-tts
الاستخدام: python tts_local.py script.md --out out/voice.wav --lang ar

موديل XTTS بيدعم العربية. أول تشغيل بينزّل الموديل (بيحتاج نت مرة واحدة).
"""
import argparse
import pathlib
import re

from TTS.api import TTS

DEFAULT_MODEL = "tts_models/multilingual/multi-dataset/xtts_v2"


def clean_text(text):
    """يشيل علامات التنسيق اللي مش المفروض تتقرأ."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"\[[^\]]*\]", " ", text)      # [الهوك] [تحقق: ...]
    text = re.sub(r"[*_#>|]", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{2,}", "\n", text).strip()


def main():
    p = argparse.ArgumentParser(description="تعليق صوتي محلي")
    p.add_argument("text_file")
    p.add_argument("--out", default="out/voice.wav")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--lang", default="ar")
    p.add_argument("--speaker", default=None, help="اسم المتحدث لو الموديل متعدد الأصوات")
    p.add_argument("--speaker-wav", default=None, help="عيّنة صوت للاستنساخ")
    args = p.parse_args()

    text = clean_text(pathlib.Path(args.text_file).read_text(encoding="utf-8"))
    if not text:
        raise SystemExit("الملف فاضي بعد التنضيف.")

    tts = TTS(args.model)
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    kwargs = {"text": text, "file_path": str(out), "language": args.lang}
    if args.speaker:
        kwargs["speaker"] = args.speaker
    if args.speaker_wav:
        kwargs["speaker_wav"] = args.speaker_wav

    tts.tts_to_file(**kwargs)
    print(f"اتكتب: {out}  ({len(text.split())} كلمة)")


if __name__ == "__main__":
    main()
