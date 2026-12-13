---
name: visual-generation
description: تجهيز صور الفيديو محليًا، توليد مشاهد بـ ComfyUI بالكود، إزالة الخلفية، وتكبير الصور الضعيفة. استخدمها لما المستخدم محتاج صور أو مشاهد للريل، أو خلفيات شفافة، أو صور مشوشة عايز يرقّيها قبل المونتاج.
---

# تجهيز الصور

الصور هي النص البصري للفيديو. المهارة دي بتولّد أو تجهّز المشاهد بمقاس الريل 1080×1920، وتطلعها نضيفة وجاهزة للمونتاج.

## المتطلبات

```bash
pip install rembg onnxruntime      # إزالة الخلفية
pip install pillow                 # معالجة الصور
```

- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) للتوليد (GPL-3.0، شغال على كارت شاشة أو CPU ببطء):

```bash
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ComfyUI && pip install -r requirements.txt
python main.py --listen 127.0.0.1 --port 8188
```

- [Real-ESRGAN ncnn](https://github.com/xinntao/Real-ESRGAN/releases) للتكبير: نزّل `realesrgan-ncnn-vulkan` وحطه في الـ PATH (نسخة ncnn مش محتاجة كارت قوي).

## 1) توليد المشاهد من ComfyUI

في واجهة ComfyUI: ركّب الـ workflow اللي عايزه، بعدين **Workflow → Export (API)** واحفظ الملف `work/comfy_workflow_api.json`. الملف ده هو اللي بيتشغّل بالكود.

```bash
python "${CLAUDE_SKILL_DIR}/scripts/comfy_prompt.py" work/comfy_workflow_api.json \
  --out work/images --host http://127.0.0.1:8188
```

بيدفع الـ workflow، يستنى لحد ما يخلص، وينزّل كل الصور في المجلد. `--timeout` لزيادة وقت الانتظار (افتراضي 900 ثانية).

نصايح عملية:
- خلّي مقاس التوليد 768×1344 أو 832×1472 (نسبة 9:16)، والتكبير بعدين.
- ثبّت `seed` لو عايز نفس الستايل في كل المشاهد، وغيّره بس في وصف المشهد.
- أسماء الموديلات جوه الـ workflow لازم تكون متحمّلة عندك بنفس الاسم، وإلا ComfyUI بيرفض الطلب.

بديل بالكود من غير واجهة (لو مش عايز ComfyUI):

```python
from diffusers import AutoPipelineForText2Image
import torch
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.float16, variant="fp16")
pipe.to("cuda")
img = pipe(prompt="scene description, cinematic, vertical", num_inference_steps=2, guidance_scale=0.0, height=1344, width=768).images[0]
img.save("work/images/scene_01.png")
```

## 2) إزالة الخلفية

```bash
python "${CLAUDE_SKILL_DIR}/scripts/remove_bg.py" work/images work/images_nobg --model u2net
```

بيشتغل على مجلد كامل ويطلع PNG بخلفية شفافة. موديلات متاحة: `u2net` (افتراضي، أسرع)، `isnet-general-use` (أدق في التفاصيل)، `birefnet-general` (أحسن حواف، أبطأ).

## 3) تكبير الصور الضعيفة

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/upscale.sh" work/images_nobg work/images_hd 4
```

`4` هي معامل التكبير (2 أو 3 أو 4). لو الأمر قال مش لاقي `realesrgan-ncnn-vulkan`، يبقى مش في الـ PATH.

## 4) ضبط المقاس النهائي

أي صورة قبل المونتاج لازم تكون 1080×1920 أو أكبر بنفس النسبة:

```bash
mkdir -p work/images_final
for f in work/images_hd/*.png; do
  ffmpeg -y -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1" \
    "work/images_final/$(basename "$f")"
done
```

## 5) تشييك قبل المونتاج

```bash
# كل الصور بنفس المقاس؟
python -c "
from PIL import Image; import glob
for f in sorted(glob.glob('work/images_final/*')):
    print(f, Image.open(f).size)
"
```

- المقاس 1080×1920 لكل صورة، ومفيش صورة مقطوعة في وش حد.
- عدد الصور مناسب للمدة: مشهد كل 3-5 ثواني كفاية (45 ثانية ≈ 10-12 صورة).
- مفيش صور متكررة أو مشابهة لدرجة تبان زي سلايدشوت بايظ.
- لو فيه نص في الصورة، اتأكد إنه مقروء على الموبايل.

## لو حاجة باظت

| المشكلة | السبب | الحل |
|---|---|---|
| ComfyUI بيرفض الـ prompt | اسم موديل مش موجود | نزّل نفس الموديل أو عدّل الاسم في الـ workflow |
| `خلص الوقت والمخرج لسه مجاش` | الطلب لسه شغال | افتح واجهة ComfyUI وشوف الطابور، وزوّد `--timeout` |
| الخلفية فيها بقايا | موديل مش مناسب للصورة | جرّب `--model isnet-general-use` أو `birefnet-general` |
| التكبير بطيء جدًا | بيشتغل على CPU | قلّل المعامل لـ 2، أو كبّر المشاهد الحرجة بس |
| الصورة مقطوعة | نسبة مش 9:16 | عدّي خطوة المقاس النهائي بـ `crop` |

## الملفات اللي مع المهارة

- `scripts/comfy_prompt.py` — تشغيل workflow ComfyUI وتنزيل الناتج.
- `scripts/remove_bg.py` — إزالة خلفية مجلد صور.
- `scripts/upscale.sh` — تكبير بـ Real-ESRGAN ncnn.

نفس الملفات موجودة في `Visuals/templates/` لو شغال من نسخة المستودع.
