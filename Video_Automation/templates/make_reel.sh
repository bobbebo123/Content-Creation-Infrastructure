#!/usr/bin/env bash
# من مجلد صور + تعليق صوتي + ترجمة → ريل جاهز 1080×1920، بأمر واحد.
# الاستخدام: ./make_reel.sh imgs/ voice.wav subs.srt reel.mp4 [font]
set -euo pipefail

IMGS="${1:?الاستخدام: make_reel.sh imgs/ voice.wav subs.srt out.mp4 [font]}"
VOICE="${2:?الاستخدام: make_reel.sh imgs/ voice.wav subs.srt out.mp4 [font]}"
SRT="${3:?الاستخدام: make_reel.sh imgs/ voice.wav subs.srt out.mp4 [font]}"
OUT="${4:?الاستخدام: make_reel.sh imgs/ voice.wav subs.srt out.mp4 [font]}"
FONT="${5:-Cairo}"

HERE="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VOICE")
FILES=$(find "$IMGS" -maxdepth 1 -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \) | sort)
COUNT=$(printf '%s\n' "$FILES" | grep -c . || true)
[ "$COUNT" -gt 0 ] || { echo "مفيش صور في $IMGS" >&2; exit 1; }

PER=$(python3 -c "print(max(float('$DUR')/$COUNT, 0.8))")
echo "المدة: ${DUR}ث | الصور: $COUNT | كل صورة: ${PER}ث"

i=0
while IFS= read -r f; do
  [ -n "$f" ] || continue
  ffmpeg -nostdin -loglevel error -y -loop 1 -t "$PER" -i "$f" \
    -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30" \
    -c:v libx264 -crf 20 -pix_fmt yuv420p "$TMP/$(printf '%03d' "$i").mp4"
  i=$((i + 1))
done <<< "$FILES"

: > "$TMP/list.txt"
for f in "$TMP"/*.mp4; do printf "file '%s'\n" "$f" >> "$TMP/list.txt"; done

ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i "$TMP/list.txt" -i "$VOICE" -shortest \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k "$TMP/base.mp4"

bash "$HERE/burn_subs.sh" "$TMP/base.mp4" "$SRT" "$OUT" "$FONT"
echo "تمام: $OUT"
