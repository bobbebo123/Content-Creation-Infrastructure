#!/usr/bin/env bash
# تنضيف الصوت وتوحيد مستواه لفيديو سوشيال (-14 LUFS).
# الاستخدام: ./clean_audio.sh voice.wav out/voice_clean.wav
set -euo pipefail

IN="${1:?الاستخدام: clean_audio.sh input.wav output.wav}"
OUT="${2:?الاستخدام: clean_audio.sh input.wav output.wav}"

mkdir -p "$(dirname "$OUT")"

ffmpeg -y -i "$IN" \
  -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=10:release=200,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 -c:a pcm_s16le "$OUT"

echo "تمام: $OUT"
