# Content-Creation-Infrastructure

مستودع واحد فيه الأدوات والمكتبات المجانية والمفتوحة المصدر اللي بنستخدمها في صناعة المحتوى:
من الفكرة، للسكريبت، للتعليق الصوتي، للصور، للمونتاج، لحد الفيديو الجاهز للنشر.

**كل الأدوات هنا مجانية ومفتوحة المصدر وموجودة على GitHub. مفيش أداة مدفوعة ولا اشتراك ولا مفتاح API.**

> آخر تحقق من الرخصة وآخر تحديث لكل أداة: **13 ديسمبر 2026**، والبيانات متسحوبة من GitHub API في نفس اليوم.
> لو بقالك فترة بتقرا الملف ده، افتح اللينك وشوف بنفسك قبل ما تعتمد على التاريخ.

---

## المستودع متقسم إزاي

| المجلد | بيغطي إيه |
|---|---|
| `Scripts/` | توليد الأفكار، البحث، وكتابة السكريبت |
| `Audio/` | التفريغ الصوتي، التعليق الصوتي، تنضيف الصوت |
| `Visuals/` | توليد الصور، إزالة الخلفية، تحسين الجودة، معالجة الصور |
| `Video_Automation/` | المونتاج البرمجي، الترجمة، إنتاج الفيديو |
| `WORKFLOW.md` | الخط الكامل من الفكرة للريل، أمر ورا أمر |
| `skills/` | حزمة مهارات Claude Code، مرحلة لكل مهارة، بتتركب بأمر واحد |

كل مجلد فيه `README.md` بيشرح أدواته وإزاي تثبتها، وجواه `templates/` فيها قوالب تشغيل جاهزة.

---

## التسطيب بأمر واحد (Claude Code)

المستودع ده حزمة مهارات: كل مرحلة في الخط ليها مهارة جاهزة، وكل مهارة شايلة القوالب بتاعتها جواها، فبتشتغل لوحدها بعد التسطيب من غير ما تفتح المستودع.

```bash
npx skills add bobbebo123/Content-Creation-Infrastructure --agent claude-code --yes --global
```

بعد الأمر ده بتلاقي المهارات الخمسة في `~/.claude/skills/`، وبتنادي عليها في Claude Code بالاسم:

| المهارة | تنادي عليها بـ | بتعمل إيه |
|---|---|---|
| `script-writing` | `/script-writing` | سكريبت من موضوع: هوك وجسم وخاتمة، بموديل محلي |
| `audio-production` | `/audio-production` | تفريغ لـ srt، تعليق صوتي عربي، تنضيف الصوت على -14 LUFS |
| `visual-generation` | `/visual-generation` | مشاهد من ComfyUI، إزالة خلفية، تكبير بـ Real-ESRGAN |
| `video-automation` | `/video-automation` | صور + صوت = ريل 1080×1920، وحرق الترجمة |
| `content-workflow` | `/content-workflow` | الخط كامل من الفكرة للريل الجاهز |

تفاصيل الأمر:

- محتاج Node.js 22.20 أو أحدث.
- `--global` بتحط المهارات في `~/.claude/skills/` وتفضل متاحة في كل المشاريع. شيلها لو عايز المهارات في مشروع واحد بس (بتنزل في `.claude/skills/` جوه المشروع).
- `--agent claude-code` بتحدد العميل. من غيرها الـ CLI بيسألك تختار.
- `--yes` بتخلّي التسطيب يمشي من غير أسئلة، مناسب للسكربتات.
- عايز تشوف المهارات قبل التسطيب؟ `npx skills add bobbebo123/Content-Creation-Infrastructure --list`.
- تحديث المهارات بعد أي تعديل في المستودع: `npx skills update`.
- شيلها بـ `npx skills remove script-writing audio-production visual-generation video-automation content-workflow`.

كل مهارة فيها `SKILL.md` بيبدأ بـ frontmatter فيه `name` و`description` (الوصف بيقول إمتى تُستخدم المهارة)، وبعده المتطلبات والخطوات والأوامر الجاهزة وتشخيص المشاكل.

---

## الخط الكامل

```
فكرة  →  بحث  →  سكريبت  →  صوت  →  صور/مشاهد  →  مونتاج  →  ترجمة  →  نشر
Ollama  SearXNG  Ollama      Coqui    ComfyUI       FFmpeg    WhisperX   يدوي
        Crawl4AI  +قالب      Piper    rembg         MoviePy   + FFmpeg
                              FFmpeg   Real-ESRGAN
```

---

## أدوات كل مرحلة

### 1) Scripts — الفكرة والبحث والسكريبت

| الأداة | بتعمل إيه في خط الإنتاج | الرخصة | آخر تحديث | نجوم |
|---|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | تشغّل موديل لغوي على جهازك: أفكار، عناوين، سكريبت كامل بدون إنترنت | MIT | 2026-12-13 | 190k |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | نفس الشغل بس أخف، بيشتغل على جهاز ضعيف أو موبايل | MIT | 2026-12-13 | 139k |
| [LocalAI](https://github.com/mudler/LocalAI) | سيرفر محلي واحد يخدم نص وصوت وصور بنفس شكل OpenAI API | MIT | 2026-12-13 | 51k |
| [SearXNG](https://github.com/searxng/searxng) | محرك بحث تجميعي تشغّله بنفسك: نتايج بحث من غير تتبع | AGPL-3.0 | 2026-12-12 | 40k |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | يحوّل أي صفحة ويب لنص نضيف يصلح مرجع للسكريبت | Apache-2.0 | 2026-11-30 | 89k |
| [Langflow](https://github.com/langflow-ai/langflow) | تركيب سلسلة (فكرة → بحث → سكريبت) بواجهة سحب وإفلات | MIT | 2026-12-13 | 157k |

### 2) Audio — الصوت

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | نجوم |
|---|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | تفريغ صوتي سريع (كلام → نص)، الخيار الافتراضي | MIT | 2026-11-25 | 27k |
| [openai/whisper](https://github.com/openai/whisper) | الأصل: أدق شوية وأبطأ | MIT | 2026-08-31 | 114k |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | نفس التفريغ بلغة C++، شغال على CPU عادي | MIT | 2026-12-11 | 56k |
| [WhisperX](https://github.com/m-bain/whisperX) | تفريغ بتوقيت لكل كلمة + تمييز المتحدثين، ده اللي بيطلّع ترجمة مظبوطة | BSD-2-Clause | 2026-11-21 | 27k |
| [Coqui TTS (نسخة idiap)](https://github.com/idiap/coqui-ai-TTS) | تعليق صوتي (TTS) ويدعم العربية عبر موديل XTTS | MPL-2.0 | 2026-12-13 | 2.4k |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | TTS خفيف وسريع جدًا، فيه أصوات عربية جاهزة | GPL-3.0 | 2026-12-13 | 6.6k |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | استنساخ صوت من عيّنة قصيرة | MIT | 2026-12-08 | 16k |
| [Kokoro](https://github.com/hexgrad/kokoro) | TTS صغير بجودة عالية، بس للإنجليزي أساسًا | Apache-2.0 | 2025-08-06 (بطيء) | 11k |
| [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | تحويل صوتك لصوت تاني بعد التسجيل | MIT | 2026-08-04 | 38k |
| [Ultimate Vocal Remover](https://github.com/Anjok07/ultimatevocalremovergui) | فصل الغنا عن الموسيقى (ستيمات) | رخصة UVR 6 الخاصة (كود UVR فقط) | 2026-12-12 | 28k |
| [Demucs](https://github.com/facebookresearch/demucs) | نفس فكرة الفصل بالكود، **متوقف** (أرشيف أبريل 2024) | MIT | 2024-04-24 | 10k |

### 3) Visuals — الصور

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | نجوم |
|---|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | توليد صور وفيديو AI بسلسلة عُقد، وفيه API للتشغيل الآلي | GPL-3.0 | 2026-12-13 | 151k |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | واجهة التوليد الكلاسيكية، لسه شغالة بس تطويرها بقى بطيء | AGPL-3.0 | 2026-03-02 | 165k |
| [Diffusers](https://github.com/huggingface/diffusers) | مكتبة بايثون لتوليد الصور والفيديو بالكود | Apache-2.0 | 2026-12-11 | 35k |
| [rembg](https://github.com/danielgatis/rembg) | إزالة خلفية الصور، صورة أو مجلد كامل | MIT | 2026-12-04 | 26k |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | تكبير وتحسين جودة الصور والفيديو | BSD-3-Clause | 2024-08-06 (بطيء) | 38k |
| [GFPGAN](https://github.com/TencentARC/GFPGAN) | إصلاح الوجوه المشوشة أو القديمة | Apache-2.0 | 2024-07-26 (بطيء) | 38k |
| [IOPaint](https://github.com/Sanster/IOPaint) | مسح أي عنصر من الصورة (inpainting)، **متوقف** (أرشيف أبريل 2025) | Apache-2.0 | 2025-04-29 | 23k |
| [libvips](https://github.com/libvips/libvips) | معالجة صور سريعة جدًا بالكود: قص، مقاسات، ضغط | LGPL-2.1 | 2026-12-13 | 12k |

### 4) Video_Automation — الفيديو

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | نجوم |
|---|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | العمود الفقري: قص، دمج، ترجمة، ضغط، تحويل صيغ | LGPL-2.1 (وبناء GPL لو حبيت) | 2026-12-13 | 69k |
| [MoviePy](https://github.com/Zulko/moviepy) | مونتاج بالبايثون: سلايدشوت، نصوص، تراكبات، صوت | MIT | 2026-08-26 | 15k |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | يقص السكتات الصامتة أوتوماتيك | Unlicense | 2026-12-13 | 6.4k |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | تنزيل فيديو/صوت للمراجع والمونتاج | Unlicense | 2026-12-13 | 215k |
| [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | يكتشف تغيّر المشاهد ويقسّم الفيديو | BSD-3-Clause | 2026-12-05 | 5.8k |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | نقل التايم لاين بين برامج المونتاج | Apache-2.0 | 2026-12-09 | 2.2k |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | يجمع فيديو قصير من موضوع واحد: سكريبت + صوت + مشاهد | MIT | 2026-12-13 | 149k |
| [Blender](https://github.com/blender/blender) | 3D وأنيميشن، وفيه مونتاج بسيط جواه | GPL-2.0+ | 2026-12-12 | 23k |
| [Shotcut](https://github.com/mltframework/shotcut) | مونتاج بواجهة رسومية على ويندوز | GPL-3.0 | 2026-12-12 | 16k |
| [OBS Studio](https://github.com/obsproject/obs-studio) | تسجيل الشاشة والبث | GPL-2.0 | 2026-12-13 | 81k |

**توليد الفيديو بالـ AI:** Wan 2.2 و HunyuanVideo و CogVideoX و Mochi و Stable Video Infinity و Hyperframes متوثقين في [`Video_Automation/README.md`](Video_Automation/README.md). خد بالك: كلهم (ما عدا Hyperframes) محتاجين كارت شاشة قوي — التفاصيل والبدائل المجانية مكتوبة هناك.

---

## القوالب الجاهزة

| الملف | بيعمل إيه |
|---|---|
| `Scripts/templates/generate_script.py` | ياخد موضوع ويطلّع سكريبت كامل من موديل محلي |
| `Scripts/templates/script_prompt_ar.md` | قالب البرومبت اللي بيتحكم في شكل السكريبت |
| `Audio/templates/transcribe.py` | يفرّغ أي صوت أو فيديو لـ srt + txt |
| `Audio/templates/tts_local.py` | يحوّل السكريبت لصوت wav |
| `Audio/templates/clean_audio.sh` | ينضّف الصوت ويظبط مستواه على -14 LUFS |
| `Visuals/templates/remove_bg.py` | يشيل خلفية كل الصور في مجلد |
| `Visuals/templates/upscale.sh` | يكبّر الصور 2x أو 4x |
| `Visuals/templates/comfy_prompt.py` | يشغّل workflow من ComfyUI بالكود |
| `Video_Automation/templates/slideshow_to_video.py` | صور + تعليق صوتي = فيديو 1080×1920 |
| `Video_Automation/templates/burn_subs.sh` | يحرق الترجمة على الفيديو بستايل موحّد |
| `Video_Automation/templates/make_reel.sh` | مجلد صور + صوت + srt → ريل جاهز |

كل قالب فيه في أوله سطرين بيقولوا إيه اللي محتاج يتثبت وإزاي يتشغّل.

---

## البدء السريع

```bash
git clone https://github.com/bobbebo123/Content-Creation-Infrastructure.git
cd Content-Creation-Infrastructure
python -m venv .venv
# لينكس/ماك
. .venv/bin/activate
# ويندوز
# .venv\Scripts\activate
```

بعد كده ثبّت اللي محتاجه بس، من README المجلد اللي هتشتغل فيه. مفيش داعي تثبّت كل حاجة مرة واحدة.

**FFmpeg لازم يكون متسطّب وفي الـ PATH** قبل أي حاجة في `Audio/` أو `Video_Automation/`.

---

## قواعد المستودع

1. **مفيش أي مفتاح أو توكن أو باسورد في أي ملف.** لو أداة محتاجة مفتاح، يتحط في متغير بيئة على جهازك (`export X=...`) أو في ملف `.env` مستثنى في `.gitignore`، مش هنا.
2. **مفيش أدوات مدفوعة ولا اشتراكات.** أي أداة جديدة لازم تكون مفتوحة المصدر ولها رخصة مكتوبة.
3. **كل أداة تتوثّق بلينك + رخصة + تاريخ آخر تحديث.** لو أداة اتوقفت، بنكتب إنها اتوقفت بدل ما نسيبها تبان شغالة.
4. **القوالب لازم تشتغل من غير تعديل** غير المسارات والمدخلات.

## ملاحظة على التراخيص

- **MIT / Apache-2.0 / BSD / Unlicense**: استخدام حر، حتى في منتج تجاري مغلق.
- **MPL-2.0**: تعديلاتك على ملفات المكتبة نفسها لازم تنشرها، لكن مشروعك اللي بيستخدمها ممكن يفضل مغلق.
- **GPL / AGPL**: لو وزّعت برنامج بيستخدم الأداة دي، لازم تنشر الكود المصدري بتاعك. AGPL بتمتد كمان لو قدّمت الخدمة أونلاين. للاستخدام الشخصي في القنوات مش مشكلة.
- **FFmpeg**: الرخصة بتاعة البناء اللي بتستخدمه (LGPL افتراضيًا، GPL لو فيه مكونات معينة).
