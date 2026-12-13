#!/usr/bin/env bash
# حرق الترجمة على الفيديو بستايل مناسب للموبايل.
# الاستخدام: ./burn_subs.sh in.mp4 subs.srt out.mp4 [اسم-الخط]
set -euo pipefail

IN="${1:?الاستخدام: burn_subs.sh in.mp4 subs.srt out.mp4 [font]}"
SRT="${2:?الاستخدام: burn_subs.sh in.mp4 subs.srt out.mp4 [font]}"
OUT="${3:?الاستخدام: burn_subs.sh in.mp4 subs.srt out.mp4 [font]}"
FONT="${4:-Cairo}"

STYLE="FontName=${FONT},FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=1,Outline=2,Shadow=1,MarginV=90,Alignment=2,Bold=1"

ffmpeg -y -i "$IN" \
  -vf "subtitles=${SRT}:force_style='${STYLE}'" \
  -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
  -c:a copy "$OUT"

echo "تمام: $OUT"
