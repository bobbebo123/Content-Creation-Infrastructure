# Audio — الصوت

المرحلة التانية: كلام مكتوب يتحول لصوت، أو صوت يتفهم ويتفرّغ ويتنضف.

## الأدوات

| الأداة | وظيفتها | الرخصة | آخر تحديث |
|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | تفريغ صوتي سريع ودقيق (كلام → نص) | MIT | 2026-11-25 |
| [openai/whisper](https://github.com/openai/whisper) | الأصل، مرجع للمقارنة | MIT | 2026-08-31 |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | تفريغ على CPU عادي بدون كارت شاشة | MIT | 2026-12-11 |
| [WhisperX](https://github.com/m-bain/whisperX) | تفريغ بتوقيت لكل كلمة + تمييز المتحدثين | BSD-2-Clause | 2026-11-21 |
| [Coqui TTS (idiap)](https://github.com/idiap/coqui-ai-TTS) | تعليق صوتي، ويدعم العربية عبر XTTS | MPL-2.0 | 2026-12-13 |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | TTS خفيف جدًا وسريع | GPL-3.0 | 2026-12-13 |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | استنساخ صوت من عيّنة قصيرة | MIT | 2026-12-08 |
| [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | تحويل الصوت لصوت تاني | MIT | 2026-08-04 |
| [Ultimate Vocal Remover](https://github.com/Anjok07/ultimatevocalremovergui) | فصل الغنا عن الموسيقى | رخصة UVR 6 الخاصة | 2026-12-12 |
| [Demucs](https://github.com/facebookresearch/demucs) | فصل الستيمات بالكود، **متوقف** | MIT | 2024-04-24 |

## إيه اللي تختاره امتى

- **تفريغ عربي:** `faster-whisper` بموديل `large-v3`. لو الكلام سريع أو فيه لهجة تقيلة، جرّب `whisperx` لأنه بيظبط التوقيت لكل كلمة، والترجمة بتطلع أدق.
- **تعليق صوتي عربي:** `Coqui XTTS` أول اختيار. لو الجهاز ضعيف أو عايز سرعة، `Piper` بصوت عربي (`ar_JO-kareem`).
- **صوتك انت:** سجّل بنفسك، نضّفه بـ `clean_audio.sh`، ولو عايز تحوّله لصوت تاني استخدم RVC بعد التسجيل.
- **موسيقى في الخلفية:** فصل الستيمات بـ UVR، وخد النسخة اللي من غير غنا.

## التثبيت

```bash
pip install faster-whisper          # التفريغ
pip install coqui-tts               # التعليق الصوتي (نسخة idiap)
# FFmpeg لازم يكون في الـ PATH (للـ clean_audio.sh)
```

## القوالب

```bash
# تفريغ
python templates/transcribe.py input.mp4 --out out --lang ar --model large-v3

# تعليق صوتي
python templates/tts_local.py out/script.md --out out/voice.wav --lang ar

# تنضيف الصوت
bash templates/clean_audio.sh out/voice.wav out/voice_clean.wav
```

`clean_audio.sh` بيعمل تلات حاجات: يقص الترددات الواطية (دوشة)، يشيل نويز، ويوحّد المستوى على **-14 LUFS** وهو المستوى اللي المنصات بتظبط عليه.
