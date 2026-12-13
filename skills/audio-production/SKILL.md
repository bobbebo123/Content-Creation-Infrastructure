---
name: audio-production
description: إنتاج الصوت للفيديو محليًا، تفريغ صوت أو فيديو لترجمة srt، تعليق صوتي عربي من نص، وتنضيف الصوت وظبط مستواه. استخدمها لما المستخدم عنده سكريبت وعايز صوت، أو تسجيل وعايز ترجمة، أو صوت واطي أو مش نضيف قبل المونتاج.
---

# إنتاج الصوت

تلات شغلات بس: نص → صوت (تعليق)، صوت → نص (ترجمة)، وصوت → صوت نضيف بمستوى ثابت. كلها محلية بمكتبات مفتوحة المصدر.

## المتطلبات

```bash
# FFmpeg لازم يكون في الـ PATH (بيستخدم في التنضيف والفحص)
# لينكس: sudo apt install ffmpeg   |   ماك: brew install ffmpeg   |   ويندوز: winget install ffmpeg

pip install faster-whisper     # التفريغ
pip install coqui-tts          # التعليق الصوتي (نسخة idiap من Coqui، فيها XTTS v2 ويدعم العربي)
```

أول تشغيل لـ XTTS بينزّل الموديل (محتاج نت مرة واحدة، وبعدها كله أوفلاين).

## 1) نص → تعليق صوتي

```bash
python "${CLAUDE_SKILL_DIR}/scripts/tts_local.py" work/script/script.md \
  --out work/audio/voice_raw.wav --lang ar
```

- بينضّف النص قبل القراءة: بيشيل `[الهوك]` و`[تحقق: ...]` وعلامات الماركداون، فمتشيلهم إنت.
- `--speaker-wav sample.wav` لاستنساخ صوت من عيّنة قصيرة (15-30 ثانية، بدون موسيقى في الخلفية).
- بديل أخف وأسرع على CPU: [Piper](https://github.com/OHF-Voice/piper1-gpl) بأصوات عربية جاهزة:

```bash
pip install piper-tts
piper -m ar_JO-kareem-medium.onnx -f work/audio/voice_raw.wav < work/script/script.txt
```

مشكلة شائعة: الصوت بيقرا النص كله مرة واحدة بلا وقفات. حلّها إنك تقسم السكريبت لفقرات قصيرة وتعمل ملف لكل فقرة، وتلزقهم بعدين (الأمر في خطوة 3).

## 2) صوت أو فيديو → ترجمة srt

```bash
python "${CLAUDE_SKILL_DIR}/scripts/transcribe.py" work/audio/voice.wav \
  --out work/audio --lang ar --model large-v3
```

بيطلعلك `voice.srt` و`voice.txt`. الخيارات: `--model` (`large-v3` أدق، `medium` أسرع)، `--device` (`auto`/`cpu`/`cuda`)، `--lang`.

دقة أحسن للتوقيت لكل كلمة ولتمييز المتحدثين؟ [WhisperX](https://github.com/m-bain/whisperX) (`pip install whisperx`) بيطلّع word-level timestamps، وده اللي بيفرق في الترجمة المحروقة.

راجع الـ srt قبل الحرق: سطرين كتير بيتكسروا غلط، والترجمة اللي بتتقطع أسوأ من مفيش ترجمة.

## 3) تنضيف الصوت وظبط المستوى

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/clean_audio.sh" work/audio/voice_raw.wav work/audio/voice.wav
```

بيعمل: highpass عند 80 هرتز، إزالة ضوضاء `afftdn`، كومبريشن، وتوحيد مستوى `loudnorm` على **-14 LUFS** (المستوى اللي المنصات بتستهدفه)، خرج 48 كيلو هرتز مونو PCM.

اللزق والدمج لو قسّمت التعليق:

```bash
printf "file '%s'\n" work/audio/parts/*.wav > work/audio/list.txt
ffmpeg -y -f concat -safe 0 -i work/audio/list.txt -c:a pcm_s16le work/audio/voice_raw.wav
```

## 4) (اختياري) فصل الغنا عن الموسيقى

لو عندك مقطع فيه موسيقى وعايز الستيم لوحده:

```bash
pip install demucs
demucs --two-stems=vocals track.wav -o work/audio/stems
```

خد بالك: Demucs متوقف (أرشيف أبريل 2024) وبياكل رام كتير. البديل بواجهة رسومية هو [Ultimate Vocal Remover](https://github.com/Anjok07/ultimatevocalremovergui)، وليه رخصة خاصة.

## 5) تشييك قبل التسليم

```bash
ffprobe -v error -show_entries format=duration,bit_rate -show_entries stream=codec_name,sample_rate,channels -of default=nw=1 work/audio/voice.wav
ffmpeg -hide_banner -i work/audio/voice.wav -af loudnorm=print_format=summary -f null - 2>&1 | tail -12
```

- المدة قريبة من طول السكريبت المتوقع.
- الـ input/output I في تقرير loudnorm قريبين من -14.
- مفيش صوت بيتقطع في آخر ثانية، ولا سكوت طويل في الأول.

## لو حاجة باظت

| المشكلة | السبب | الحل |
|---|---|---|
| `ffmpeg: command not found` | مش في الـ PATH | ثبّته واعمل restart للترمنال |
| XTTS بيرمي خطأ في التحميل | نت مقطوع أول مرة | شغّل مرة بنت، بعدها الموديل متخزّن محليًا |
| الصوت طالع واطي | مستوى المصدر واطي | عدّي `clean_audio.sh` قبل أي حاجة |
| الترجمة العربي طالعة غلط | لغة مش محددة | `--lang ar` صريحة |
| التفريغ بطيء جدًا | موديل كبير على CPU | `--model medium --device cpu` |

## الملفات اللي مع المهارة

- `scripts/transcribe.py` — تفريغ لـ srt + txt بـ faster-whisper.
- `scripts/tts_local.py` — تعليق صوتي محلي بـ XTTS v2.
- `scripts/clean_audio.sh` — تنضيف وتوحيد مستوى على -14 LUFS.

نفس الملفات موجودة في `Audio/templates/` لو شغال من نسخة المستودع.
