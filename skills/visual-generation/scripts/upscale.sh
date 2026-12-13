#!/usr/bin/env bash
# تكبير الصور بـ Real-ESRGAN (نسخة ncnn، مش محتاجة كارت شاشة قوي).
# نزّل realesrgan-ncnn-vulkan من صفحة الريلز وحطه في الـ PATH.
# الاستخدام: ./upscale.sh in/ out/ 4
set -euo pipefail

SRC="${1:?الاستخدام: upscale.sh in/ out/ [2|3|4]}"
DST="${2:?الاستخدام: upscale.sh in/ out/ [2|3|4]}"
SCALE="${3:-4}"

mkdir -p "$DST"

if ! command -v realesrgan-ncnn-vulkan >/dev/null 2>&1; then
  echo "مش لاقي realesrgan-ncnn-vulkan في الـ PATH." >&2
  echo "نزّله من: https://github.com/xinntao/Real-ESRGAN/releases" >&2
  exit 1
fi

realesrgan-ncnn-vulkan -i "$SRC" -o "$DST" -n realesrgan-x4plus -s "$SCALE" -f png
echo "تمام: $DST"
