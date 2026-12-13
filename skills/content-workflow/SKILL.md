---
name: content-workflow
description: الخط الكامل من الفكرة للريل الجاهز للنشر، سكريبت ثم صوت ثم صور ثم مونتاج ثم ترجمة ثم تشييك النشر، بأوامر متسلسلة على مهارات المستودع. استخدمها لما المستخدم يقول عايز ريل كامل من موضوع، أو يسأل عن ترتيب الخطوات، أو فين وصلنا في فيديو شغال عليه.
---

# الخط الكامل من الفكرة للريل

ده الترتيب اللي بيشتغل. كل مرحلة ليها مهارة مستقلة، والمهارة دي بتربطهم بأوامر جاهزة.

```
فكرة → سكريبت → صوت → صور → مونتاج → ترجمة → تشييك → نشر
```

## 0) التجهيز مرة واحدة

```bash
git clone https://github.com/bobbebo123/Content-Creation-Infrastructure.git
cd Content-Creation-Infrastructure

python -m venv .venv
. .venv/bin/activate            # ويندوز: .venv\Scripts\activate

pip install faster-whisper coqui-tts rembg onnxruntime "moviepy>=2.0"
# FFmpeg لازم يكون في الـ PATH
# Ollama: https://ollama.com/download  وبعدها  ollama pull llama3.1
# ComfyUI (اختياري للتوليد): https://github.com/Comfy-Org/ComfyUI
# Real-ESRGAN ncnn (اختياري للتكبير): https://github.com/xinntao/Real-ESRGAN/releases
```

مجلدات الشغل:

```bash
mkdir -p work/{script,audio,images,images_hd,video,out}
```

## 1) السكريبت

```bash
python Scripts/templates/generate_script.py \
  --topic "موضوع الفيديو" --seconds 45 --out work/script/script.md
```

المرجع الكامل: مهارة `script-writing`. الناتج: هوك + جسم + خاتمة + عنوان وهاشتاجات.

راجع السكريبت بإيدك قبل ما تكمّل. تعديل سطرين هنا بيوفر إعادة توليد الصوت كله بعدين.

## 2) الصوت

```bash
# تعليق صوتي من السكريبت
python Audio/templates/tts_local.py work/script/script.md --out work/audio/voice_raw.wav --lang ar

# تنضيف وتوحيد المستوى على -14 LUFS
bash Audio/templates/clean_audio.sh work/audio/voice_raw.wav work/audio/voice.wav

# الترجمة من الصوت
python Audio/templates/transcribe.py work/audio/voice.wav --out work/audio --lang ar --model large-v3
```

المرجع: مهارة `audio-production`. راجع `work/audio/voice.srt` قبل الحرق.

## 3) الصور

```bash
# توليد المشاهد من ComfyUI
python Visuals/templates/comfy_prompt.py work/comfy_workflow_api.json --out work/images

# إزالة الخلفية (لو محتاج خلفيات شفافة)
python Visuals/templates/remove_bg.py work/images work/images_nobg

# تكبير
bash Visuals/templates/upscale.sh work/images_nobg work/images_hd 4
```

المرجع: مهارة `visual-generation`. المقاس النهائي لكل صورة 1080×1920.

## 4) المونتاج

```bash
# الطريقة السريعة: أمر واحد
bash Video_Automation/templates/make_reel.sh \
  work/images_hd work/audio/voice.wav work/audio/voice.srt work/out/reel.mp4

# أو خطوة خطوة
python Video_Automation/templates/slideshow_to_video.py \
  --images work/images_hd --voice work/audio/voice.wav --out work/video/base.mp4
bash Video_Automation/templates/burn_subs.sh \
  work/video/base.mp4 work/audio/voice.srt work/out/reel.mp4 Cairo
```

المرجع: مهارة `video-automation`.

## 5) تشييك قبل النشر

```bash
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 work/out/reel.mp4
```

- [ ] الطول زي المطلوب (ريل 30-60 ثانية)
- [ ] المقاس 1080×1920 للريل، 1920×1080 ليوتيوب عادي
- [ ] أول 3 ثواني فيها الهوك
- [ ] الصوت مستواه ثابت ومفيش قطع في الآخر
- [ ] الترجمة مظبوطة ومقروءة على الموبايل
- [ ] مفيش موسيقى أو مادة محمية بحقوق
- [ ] السكريبت مفيش فيه رقم أو ادعاء من غير مصدر

## 6) لو حاجة باظت

| المشكلة | السبب الغالب | الحل |
|---|---|---|
| `ffmpeg: command not found` | مش في الـ PATH | ثبّته واعمل restart للترمنال |
| الترجمة العربية مربعات | مفيش خط عربي متسطّب | ثبّت Cairo أو Amiri |
| الصوت واطي أو بيعلى فجأة | مفيش loudnorm | عدّي `clean_audio.sh` قبل المونتاج |
| الفيديو تقيل جدًا | CRF واطي | ارفعه من 20 لـ 23 |
| Ollama بيرجع فاضي | الموديل مش متحمّل | `ollama pull llama3.1` |
| ComfyUI بيرفض الـ workflow | اسم موديل مش موجود | عدّل الاسم في `workflow_api.json` |

## خريطة المستودع

| المجلد | المرحلة | المهارة |
|---|---|---|
| `Scripts/` | الفكرة والسكريبت | `script-writing` |
| `Audio/` | التفريغ والتعليق والتنضيف | `audio-production` |
| `Visuals/` | توليد وتجهيز الصور | `visual-generation` |
| `Video_Automation/` | المونتاج والترجمة | `video-automation` |
| `WORKFLOW.md` | نفس الخط بأوامر أطول وشرح | — |

كل مجلد فيه `README.md` بيشرح أدواته ورخصها، و`templates/` فيها القوالب الجاهزة.
