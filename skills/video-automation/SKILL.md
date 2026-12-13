---
name: video-automation
description: تجميع الفيديو آليًا بـ FFmpeg و MoviePy، صور + تعليق صوتي = ريل 1080×1920، حرق الترجمة، وقص السكتات الصامتة. استخدمها لما المستخدم عنده صوت وصور وعايز فيديو نهائي، أو عايز يحرق ترجمة، أو ينضّف فيديو من السكتات.
---

# مونتاج الفيديو آليًا

من مجلد صور + ملف صوت + ترجمة → ريل جاهز للنشر، بأوامر بس ومن غير أي برنامج مونتاج.

## المتطلبات

```bash
# FFmpeg لازم يكون في الـ PATH
# لينكس: sudo apt install ffmpeg  |  ماك: brew install ffmpeg  |  ويندوز: winget install ffmpeg

pip install "moviepy>=2.0"     # السلايدشوت بالكود
```

## 1) الطريقة السريعة: أمر واحد للريل كامل

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/make_reel.sh" \
  work/images_hd work/audio/voice.wav work/audio/voice.srt work/out/reel.mp4 Cairo
```

الوسيطات بالترتيب: مجلد الصور، ملف الصوت، ملف الترجمة srt، ملف الخروج، واسم الخط (افتراضي `Cairo`). السكريبت بيقسّم مدة الصوت على عدد الصور، بيحرّك كل صورة على 30 إطار، بيضبط المقاس 1080×1920، بيلزق الصوت، وبعدين بيحرق الترجمة.

الخط العربي لازم يكون متسطّب على الجهاز (`Cairo` أو `Amiri` أو `Noto Naskh Arabic`)، وإلا الترجمة تطلع مربعات.

## 2) خطوة خطوة (لو محتاج تتحكم في كل مرحلة)

### صور + صوت → فيديو

```bash
python "${CLAUDE_SKILL_DIR}/scripts/slideshow_to_video.py" \
  --images work/images_hd \
  --voice work/audio/voice.wav \
  --out work/video/base.mp4
```

كل صورة بتاخد نفس المدة، وبتتقص لملء الإطار 1080×1920 بدون تشويه، مع fade بسيط. `--fps` لتغيير الإطارات (افتراضي 30).

### حرق الترجمة

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/burn_subs.sh" work/video/base.mp4 work/audio/voice.srt work/out/reel.mp4 Cairo
```

الستايل الافتراضي مناسب للموبايل: خط عريض، حدود سودا، ومكان مرتفع 90 بكسل عن تحت. عدّل الستايل من جوه السكريبت لو محتاج.

## 3) إضافات مفيدة

### قص السكتات الصامتة أوتوماتيك

```bash
pip install auto-editor
auto-editor work/video/base.mp4 --output work/video/cut.mp4
```

مفيد لو بتسجّل صوتك بنفسك وفيه وقفات كتير. شغّله على الصوت قبل المونتاج عشان الترجمة تفضل متزامنة.

### تقسيم الفيديو لمشاهد

```bash
pip install scenedetect
scenedetect -i work/video/base.mp4 detect-adaptive split-video -o work/video/scenes
```

### تنزيل مرجع من يوتيوب

```bash
pip install yt-dlp
yt-dlp -f "bv*[height<=1080]+ba/b" -o "work/refs/%(title)s.%(ext)s" "https://youtube.com/watch?v=..."
```

متستخدمش أي مادة محمية بحقوق في فيديو هينشر.

### تحويل لـ 1080×1920 بأمر FFmpeg مباشر

```bash
ffmpeg -y -i work/video/base.mp4 \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30" \
  -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k \
  work/out/reel.mp4
```

## 4) تشييك قبل النشر

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate \
  -of default=nw=1 work/out/reel.mp4
```

- المقاس 1080×1920، ومعدل الإطارات 30.
- المدة زي المطلوب (ريل 30-60 ثانية).
- الصوت مش بيتقطع في الآخر، ومستواه ثابت.
- الترجمة مقروءة ومش فوق وش حد، ومش مقطوعة عند الحواف.
- الفيديو بيفتح على الموبايل من غير تعليق (حجم معقول، CRF 20-23).

## لو حاجة باظت

| المشكلة | السبب | الحل |
|---|---|---|
| `ffmpeg: command not found` | مش في الـ PATH | ثبّته واعمل restart للترمنال |
| الترجمة مربعات | مفيش خط عربي | ثبّت Cairo/Amiri واكتب اسمه صح في الوسيط الخامس |
| الفيديو تقيل جدًا | CRF واطي | ارفع الـ CRF لـ 23 |
| الصوت والصورة مش متزامنين | الصور قليلة أو كتير | عدّل عدد الصور أو المدة لكل صورة |
| `مفيش صور في ...` | امتدادات مش مدعومة | حوّل الصور لـ png/jpg |

## الملفات اللي مع المهارة

- `scripts/make_reel.sh` — من صور + صوت + srt لريل جاهز بأمر واحد.
- `scripts/slideshow_to_video.py` — سلايدشوت عمودي بـ MoviePy.
- `scripts/burn_subs.sh` — حرق الترجمة بستايل موبايل.

نفس الملفات موجودة في `Video_Automation/templates/` لو شغال من نسخة المستودع.
