#!/usr/bin/env python3
"""صور + تعليق صوتي = فيديو عمودي 1080×1920.

التثبيت:  pip install "moviepy>=2.0"
الاستخدام:
    python slideshow_to_video.py --images images/ --voice voice.wav --out out/base.mp4

كل صورة بتاخد نفس المدة (مدة الصوت ÷ عدد الصور)، وبتتقص لملء الإطار بدون تشويه.
الترجمة بتتحرق بعد كده بـ burn_subs.sh.
"""
import argparse
import pathlib

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips, vfx

EXTS = {".png", ".jpg", ".jpeg", ".webp"}
W, H = 1080, 1920


def fill_frame(path, duration):
    clip = ImageClip(str(path)).with_duration(duration)
    if clip.w / clip.h > W / H:          # أعرض من الإطار → نضبط الطول
        clip = clip.resized(height=H)
    else:                                 # أطول من الإطار → نضبط العرض
        clip = clip.resized(width=W)
    clip = clip.cropped(x_center=clip.w / 2, y_center=clip.h / 2, width=W, height=H)
    return clip.with_effects([vfx.FadeIn(0.25), vfx.FadeOut(0.25)])


def main():
    p = argparse.ArgumentParser(description="سلايدشوت عمودي مع تعليق صوتي")
    p.add_argument("--images", required=True)
    p.add_argument("--voice", required=True)
    p.add_argument("--out", default="out/base.mp4")
    p.add_argument("--fps", type=int, default=30)
    args = p.parse_args()

    images = sorted(f for f in pathlib.Path(args.images).iterdir() if f.suffix.lower() in EXTS)
    if not images:
        raise SystemExit(f"مفيش صور في {args.images}")

    audio = AudioFileClip(args.voice)
    per = max(audio.duration / len(images), 0.8)

    clips = [fill_frame(img, per) for img in images]
    video = concatenate_videoclips(clips, method="chain").with_audio(audio)

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    video.write_videofile(str(out), fps=args.fps, codec="libx264", audio_codec="aac",
                          preset="medium", ffmpeg_params=["-crf", "20", "-pix_fmt", "yuv420p"])
    print(f"تمام: {out}  ({video.duration:.1f} ثانية، {len(images)} صورة)")


if __name__ == "__main__":
    main()
