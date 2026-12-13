#!/usr/bin/env python3
"""إزالة خلفية كل الصور في مجلد.

التثبيت:  pip install rembg onnxruntime
الاستخدام: python remove_bg.py in/ out/ --model u2net
"""
import argparse
import pathlib

from rembg import new_session, remove

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def main():
    p = argparse.ArgumentParser(description="إزالة خلفية دفعة صور")
    p.add_argument("src")
    p.add_argument("dst")
    p.add_argument("--model", default="u2net", help="u2net / isnet-general-use / birefnet-general")
    args = p.parse_args()

    src, dst = pathlib.Path(args.src), pathlib.Path(args.dst)
    if not src.is_dir():
        raise SystemExit(f"مجلد مش موجود: {src}")
    dst.mkdir(parents=True, exist_ok=True)

    session = new_session(args.model)
    done = 0
    for f in sorted(src.iterdir()):
        if f.suffix.lower() not in EXTS:
            continue
        out = dst / (f.stem + ".png")
        out.write_bytes(remove(f.read_bytes(), session=session))
        done += 1
        print("تم:", out)
    print(f"{done} صورة خلصت")


if __name__ == "__main__":
    main()
