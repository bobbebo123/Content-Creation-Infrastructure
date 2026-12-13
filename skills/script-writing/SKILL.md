---
name: script-writing
description: كتابة سكريبت فيديو قصير بالعربي بموديل لغوي محلي على الجهاز، من غير أي مفتاح API ولا اشتراك. استخدمها لما المستخدم يطلب سكريبت لريل أو يوتيوب، أو فكرة وعناوين وهوك، أو تحسين سكريبت قديم، أو بحث ومراجع قبل الكتابة.
---

# كتابة السكريبت

تحوّل موضوع واحد لسكريبت جاهز للقراءة الصوتية: هوك، جسم، خاتمة، دعوة، وعنوان مقترح. كل الشغل محلي، مفيش مفتاح ولا حساب ولا إنترنت بعد ما الموديل يتحمّل.

## المتطلبات

- Python 3.10+.
- Ollama شغال على `http://localhost:11434`، وموديل متحمّل مرة واحدة.

```bash
# لينكس/ماك
curl -fsSL https://ollama.com/install.sh | sh
# ويندوز/ماك: نزّل الـ installer من https://ollama.com/download

ollama serve            # لو مش شغال كخدمة في الخلفية
ollama pull llama3.1    # الافتراضي، بديل كويس للعربي: ollama pull qwen2.5:7b
```

جهاز ضعيف أو رام قليلة؟ نفس الشغل بـ [llama.cpp](https://github.com/ggml-org/llama.cpp) بدل Ollama:

```bash
llama-cli -m qwen2.5-7b-instruct-q4_k_m.gguf \
  -p "$(sed -e 's/{{TOPIC}}/ليه القطط بتخاف من الخيار/' -e 's/{{SECONDS}}/45/' \
        -e 's/{{AUDIENCE}}/جمهور مصري عام/' -e 's/{{STYLE}}/مصري بسيط وسريع/' \
        "${CLAUDE_SKILL_DIR}/scripts/script_prompt_ar.md")" \
  -n 700 --temp 0.8 > work/script/script.md
```

## الخطوات

### 1) جهّز مجلد الشغل

```bash
mkdir -p work/script
```

### 2) (اختياري) اجمع مراجع قبل الكتابة

لو الموضوع محتاج أرقام أو معلومات حديثة، حط المراجع في `work/script/research.md` الأول، وقول للمستخدم إن السكريبت مبني عليها.

```bash
# بحث محلي بدون تتبع (SearXNG شغال عندك)
curl -s 'http://localhost:8080/search?q=موضوع+الفيديو&format=json' | jq -r '.results[:5][] | .title + " — " + .url'

# أو اسحب صفحة كاملة كنص نضيف
pip install crawl4ai
crwl https://example.com -o markdown > work/script/research.md
```

### 3) ولّد السكريبت

```bash
python "${CLAUDE_SKILL_DIR}/scripts/generate_script.py" \
  --topic "ليه القطط بتخاف من الخيار" \
  --seconds 45 \
  --out work/script/script.md
```

الخيارات المتاحة: `--topic` (إلزامي)، `--seconds` (افتراضي 45)، `--audience` (افتراضي «جمهور مصري عام»)، `--style` (افتراضي «مصري بسيط وسريع»)، `--model`، `--host`، `--out`.
متغيرات بيئة بتحل محل الافتراضي: `OLLAMA_MODEL`، `OLLAMA_HOST`.

الناتج: `work/script/script.md` مقسوم `[الهوك]` / `[الجسم]` / `[الخاتمة + الدعوة]`، وفي آخره سطر عنوان مقترح + 3 هاشتاجات.

### 4) راجع السكريبت قبل ما يتحوّل لصوت

- الهوك في أول 3 ثواني فعلًا، جملة واحدة.
- الطول مناسب: 45 ثانية ≈ 110-120 كلمة عربي منطوق.
- مفيش `[تحقق: ...]` سايبة من غير ما تتأكد منها.
- مفيش مبالغات ولا وعود مش مضمونة.
- سطر العنوان والهاشتاجات موجودين.

عدّل الملف بإيدك أو أعِد التوليد بـ `--style` مختلف. متسيبش السكريبت لموديل يعدّله في مرحلة تانية، التعديل اليدوي أسرع وأدق.

### 5) ظبط القالب لو المشروع محتاج نبرة مختلفة

البرومبت كله في `scripts/script_prompt_ar.md` بمتغيرات `{{TOPIC}}` `{{SECONDS}}` `{{AUDIENCE}}` `{{STYLE}}`. عدّل فيه بدل ما تعدّل الكود.

## بعد السكريبت

الصوت بعد كده في مهارة `audio-production`:

```bash
python "${CLAUDE_SKILL_DIR}/../audio-production/scripts/tts_local.py" work/script/script.md --out work/audio/voice_raw.wav --lang ar
```

## لو حاجة باظت

| المشكلة | السبب الغالب | الحل |
|---|---|---|
| `مش قادر أوصل لـ Ollama` | السيرفر مش شغال | `ollama serve` في ترمنال تانية |
| الرد فاضي أو ناقص | الموديل مش متحمّل | `ollama pull llama3.1` |
| الرد إنجليزي | البرومبت اتعدّل أو الموديل صغير | استخدم `qwen2.5:7b` أو رجّع `script_prompt_ar.md` للأصل |
| التوليد واقف دقيقة+ | موديل كبير على CPU | موديل أصغر (`llama3.2:3b`) أو زوّد `--timeout` في الاستدعاء |
| السكريبت أطول من اللازم | `--seconds` مش مطابق | قلّل `--seconds` وأعد التوليد |

## الملفات اللي مع المهارة

- `scripts/generate_script.py` — يستدعي Ollama ويكتب السكريبت.
- `scripts/script_prompt_ar.md` — قالب البرومبت وقواعد الكتابة.

لو شغال من نسخة المستودع المستنسخة، نفس الملفين موجودين في `Scripts/templates/`.
