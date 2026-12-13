# من الفكرة للريل — الخط كامل

الملف ده هو "قالب التشغيل" الكبير: كل خطوة بأمرها. المفروض متحتاجش تبحث تاني، تمشي من فوق لتحت.

الافتراض: المشروع في مجلد شغلك، و FFmpeg في الـ PATH، والبيئة `.venv` شغالة.

```bash
mkdir -p work/{script,audio,images,video,out}
```

---

## 1) الفكرة والسكريبت

**الأداة:** Ollama + قالب البرومبت.

```bash
ollama pull llama3.1          # مرة واحدة
python Scripts/templates/generate_script.py \
  --topic "ليه القطط بتخاف من الخيار" \
  --seconds 45 \
  --out work/script/script.md
```

الناتج: سكريبت مقسوم هوك / جسم / خاتمة، بلغة بسيطة، ومكتوب بطول يناسب 45 ثانية.

عايز مراجع؟ استخدم SearXNG أو Crawl4AI، وحط النص اللي تجمعه في `work/script/research.md` قبل ما تولّد، وضيفه للبرومبت لو حبيت.

---

## 2) الصوت

### 2-أ) تعليق صوتي من السكريبت

```bash
python Audio/templates/tts_local.py work/script/script.md --out work/audio/voice_raw.wav --lang ar
```

### 2-ب) تنضيف الصوت وظبط المستوى

```bash
bash Audio/templates/clean_audio.sh work/audio/voice_raw.wav work/audio/voice.wav
```

### 2-ج) لو بتسجّل صوتك بنفسك: فرّغ التسجيل لترجمة

```bash
python Audio/templates/transcribe.py work/audio/recording.m4a --out work/audio --lang ar --model large-v3
```

بيطلعلك `recording.srt` و `recording.txt`.

---

## 3) الصور

```bash
# توليد الصور من ComfyUI (لو الـ workflow بيولّد مشاهدك)
python Visuals/templates/comfy_prompt.py work/comfy_workflow_api.json --out work/images

# إزالة الخلفية من كل الصور
python Visuals/templates/remove_bg.py work/images work/images_nobg

# تكبير الصور الضعيفة قبل المونتاج
bash Visuals/templates/upscale.sh work/images_nobg work/images_hd 4
```

---

## 4) المونتاج

```bash
# الطريقة السريعة: صور + صوت → فيديو عمودي
python Video_Automation/templates/slideshow_to_video.py \
  --images work/images_hd \
  --voice work/audio/voice.wav \
  --out work/video/base.mp4

# حرق الترجمة
bash Video_Automation/templates/burn_subs.sh \
  work/video/base.mp4 work/audio/recording.srt work/out/reel.mp4 Cairo
```

أو الأمر الواحد اللي بيعمل كل حاجة:

```bash
bash Video_Automation/templates/make_reel.sh \
  work/images_hd work/audio/voice.wav work/audio/recording.srt work/out/reel.mp4
```

---

## 5) تشييك قبل النشر

- [ ] الطول زي المطلوب (ريل 30-60 ثانية، يوتيوب حسب السكريبت)
- [ ] الصوت مستواه ثابت ومفيش صوت بيتقطع في الآخر
- [ ] الترجمة مظبوطة ومقروءة على الموبايل (مش فوق وش حد، ومش مقطوعة)
- [ ] أول 3 ثواني فيها الهوك
- [ ] المقاس 1080×1920 لو ريل، 1920×1080 لو يوتيوب عادي
- [ ] مفيش موسيقى محمية بحقوق في الخلفية

---

## 6) لو حاجة باظت

| المشكلة | السبب الغالب | الحل |
|---|---|---|
| `ffmpeg: command not found` | مش متسطّب أو مش في الـ PATH | نزّله واعمل restart للترمنال |
| الترجمة العربية طالعة مربعات | مفيش خط عربي متسطّب | ثبّت خط زي Cairo أو Amiri |
| الصوت طالع واطي أو بيعلى فجأة | مفيش loudnorm | استخدم `clean_audio.sh` قبل المونتاج |
| الفيديو تقيل جدًا | CRF واطي | ارفع الـ CRF من 20 لـ 23 |
| Ollama بيرجع فاضي | الموديل مش متحمّل | `ollama pull llama3.1` |
