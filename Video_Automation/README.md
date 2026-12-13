# Video_Automation — الفيديو

المرحلة الأخيرة: الصور والصوت بيتحوّلوا لملف واحد جاهز للنشر، بترجمة محروقة وبمقاس صح.

## الأدوات

| الأداة | وظيفتها | الرخصة | آخر تحديث |
|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | قص، دمج، ترجمة، ضغط، تحويل صيغ | LGPL-2.1 (وبناء GPL اختياري) | 2026-12-13 |
| [MoviePy](https://github.com/Zulko/moviepy) | مونتاج بالبايثون | MIT | 2026-08-26 |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | قص السكتات الصامتة أوتوماتيك | Unlicense | 2026-12-13 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | تنزيل فيديو/صوت للمراجع | Unlicense | 2026-12-13 |
| [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | تقسيم الفيديو عند تغيّر المشهد | BSD-3-Clause | 2026-12-05 |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | نقل التايم لاين بين البرامج | Apache-2.0 | 2026-12-09 |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | فيديو قصير كامل من موضوع واحد | MIT | 2026-12-13 |
| [Blender](https://github.com/blender/blender) | 3D وأنيميشن | GPL-2.0+ | 2026-12-12 |
| [Shotcut](https://github.com/mltframework/shotcut) | مونتاج بواجهة رسومية | GPL-3.0 | 2026-12-12 |
| [OBS Studio](https://github.com/obsproject/obs-studio) | تسجيل الشاشة والبث | GPL-2.0 | 2026-12-13 |

## التثبيت

```bash
# FFmpeg (ويندوز: من ffmpeg.org أو winget install ffmpeg / لينكس: apt install ffmpeg)
pip install "moviepy>=2.0"
```

## القوالب

| الملف | بياخد إيه | بيطلّع إيه |
|---|---|---|
| `slideshow_to_video.py` | مجلد صور + ملف صوت | mp4 عمودي 1080×1920 |
| `burn_subs.sh` | mp4 + srt | mp4 بترجمة محروقة |
| `make_reel.sh` | صور + صوت + srt | الريل النهائي بأمر واحد |

```bash
python templates/slideshow_to_video.py --images images/ --voice voice.wav --out base.mp4
bash templates/burn_subs.sh base.mp4 voice.srt reel.mp4 Cairo
bash templates/make_reel.sh images/ voice.wav voice.srt reel.mp4
```

## الترجمة العربية

- ملف الـ srt لازم يكون **UTF-8**.
- FFmpeg بيرسم العربي صح لو فيه خط عربي متسطّب على الجهاز. ثبّت خط زي **Cairo** أو **Amiri**، وبعدها مرّر اسم الخط كباراميتر تالت لـ `burn_subs.sh`.
- لو طلعت مربعات، المشكلة في الخط مش في الملف.

## توليد الفيديو بالـ AI (موديلات مفتوحة المصدر)

| الموديل | بيعمل إيه | الرخصة | آخر تحديث | نجوم |
|---|---|---|---|---|
| [Wan 2.2](https://github.com/Wan-Video/Wan2.2) | نص → فيديو، وصورة → فيديو | Apache-2.0 | 2026-09-21 | 19.8k |
| [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) | نص/صورة → فيديو، وكمان I2V و Avatar (تحريك وش بالصوت) | رخصة Tencent Hunyuan المجتمعية (مجانية بشروط، مش رخصة مفتوحة معتمدة) | 2026-10-08 | 12.9k |
| [CogVideoX](https://github.com/zai-org/CogVideo) | نص/صورة → فيديو | Apache-2.0 | 2025-11-04 | 13.3k |
| [Mochi](https://github.com/genmoai/mochi) | نص → فيديو، من Genmo | Apache-2.0 | 2026-10-22 | 3.8k |
| [Stable Video Infinity](https://github.com/vita-epfl/Stable-Video-Infinity) | فيديو بطول غير محدود (ICLR 2026) | MIT | 2026-09-17 | 2.6k |
| [Hyperframes](https://github.com/heygen-com/hyperframes) | موشن جرافيكس بالكود: تكتب HTML ويتحوّل MP4 (مش توليد AI) | Apache-2.0 | 2026-12-13 | 102k |

**قيد حقيقي لازم تعرفه:** كل الموديلات اللي بتولّد فيديو بالـ AI هنا (Wan / Hunyuan / CogVideoX / SVI) محتاجة **كارت شاشة قوي**، والواقع إن 720p بيحتاج حوالي 24 جيجا VRAM، والرندر بياخد دقايق لكل كام ثانية فيديو. على جهاز عادي أو لابتوب من غير كارت قوي، تشغيلهم محليًا مش عملي.

البدائل المجانية:
- تجربتهم من نسخ **Hugging Face Spaces** من المتصفح (مفيش تحميل ولا GPU عندك).
- نسخة **مكمّمة (FP8 / GGUF)** على كارت 12-16 جيجا، بجودة أقل ووقت أطول.
- **Hyperframes** مختلف: بيرندر HTML لـ MP4 بالمعالج مش بالكارت، فبيشتغل على أي جهاز.

**ملاحظة رخصة:** رخصة الكود مش دايمًا هي رخصة أوزان الموديل. HunyuanVideo مثال واضح: الكود متاح، لكن الأوزان ليها رخصة مجتمعية بشروط (حد المستخدمين، الإسناد). راجع رخصة الأوزان قبل أي استخدام تجاري.

## إعدادات جاهزة

| الاستخدام | المقاس | CRF | الصوت |
|---|---|---|---|
| ريل / شورتس / تيك توك | 1080×1920 | 20 | AAC 192k |
| يوتيوب عادي | 1920×1080 | 20 | AAC 192k |
| فيديو خفيف للمشاركة | 720×1280 | 26 | AAC 128k |
