# Visuals — الصور

المرحلة التالتة: الصور اللي هتتقطع عليها الحكاية، أو المشاهد اللي هتتحرك.

## الأدوات

| الأداة | وظيفتها | الرخصة | آخر تحديث |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | توليد صور/فيديو بسلسلة عُقد + API للتشغيل الآلي | GPL-3.0 | 2026-12-13 |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | واجهة توليد كلاسيكية، تطويرها بقى بطيء | AGPL-3.0 | 2026-03-02 |
| [Diffusers](https://github.com/huggingface/diffusers) | توليد بالكود من بايثون | Apache-2.0 | 2026-12-11 |
| [rembg](https://github.com/danielgatis/rembg) | إزالة الخلفية | MIT | 2026-12-04 |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | تكبير وتحسين الجودة | BSD-3-Clause | 2024-08-06 |
| [GFPGAN](https://github.com/TencentARC/GFPGAN) | إصلاح الوجوه | Apache-2.0 | 2024-07-26 |
| [IOPaint](https://github.com/Sanster/IOPaint) | مسح عنصر من الصورة، **متوقف** | Apache-2.0 | 2025-04-29 |
| [libvips](https://github.com/libvips/libvips) | معالجة صور سريعة بالكود | LGPL-2.1 | 2026-12-13 |

## إيه اللي تختاره امتى

- **توليد مشاهد:** ComfyUI هو الخيار الأساسي، لأنه بيشتغل من ملف workflow وبيتنادى بالكود من `comfy_prompt.py`.
- **خلفية شفافة (شخصية أو منتج):** rembg.
- **صورة طلعت مشوشة أو صغيرة:** Real-ESRGAN للتكبير، وGFPGAN لو المشكلة في الوش.
- **قص وضغط دفعات كبيرة:** libvips أسرع بكتير من PIL.

## التثبيت

```bash
pip install rembg onnxruntime        # إزالة الخلفية
pip install pillow                   # لو هتشتغل بصور

# Real-ESRGAN: نزّل النسخة الجاهزة (ncnn-vulkan) من صفحة الريلز
# https://github.com/xinntao/Real-ESRGAN/releases
# وحط ملف realesrgan-ncnn-vulkan في الـ PATH

# ComfyUI: من صفحة الريبو، وبعدها شغّله على بورت 8188
```

## القوالب

```bash
python templates/remove_bg.py images/ images_nobg/
bash templates/upscale.sh images_nobg/ images_hd/ 4
python templates/comfy_prompt.py workflow_api.json --out images/
```

## ملاحظة على الموديلات

الأدوات دي مفتوحة المصدر، لكن **أوزان الموديلات** اللي بتستخدمها ليها رخص لوحدها (بعضها مش بيسمح بالاستخدام التجاري). قبل ما تنشر شغل تجاري، راجع رخصة الموديل اللي حمّلته على Hugging Face.
