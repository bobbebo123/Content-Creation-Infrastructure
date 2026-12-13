# Scripts — الفكرة والبحث والسكريبت

المرحلة الأولى: من موضوع خام لكلام جاهز يتقرأ بصوت.

## الأدوات

| الأداة | وظيفتها | الرخصة | آخر تحديث |
|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | تشغيل موديل لغوي محلي (llama, qwen, gemma...) | MIT | 2026-12-13 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | نفس الفكرة على أجهزة أضعف، أو مدمجة في برنامج | MIT | 2026-12-13 |
| [LocalAI](https://github.com/mudler/LocalAI) | سيرفر محلي واحد لكل الموديلات (نص/صوت/صور) | MIT | 2026-12-13 |
| [SearXNG](https://github.com/searxng/searxng) | بحث على الإنترنت بدون تتبع، تشغّله بنفسك | AGPL-3.0 | 2026-12-12 |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | تحويل صفحة ويب لنص نضيف للمراجع | Apache-2.0 | 2026-11-30 |
| [Langflow](https://github.com/langflow-ai/langflow) | بناء السلسلة كلها بواجهة سحب وإفلات | MIT | 2026-12-13 |

## التثبيت

```bash
# Ollama
# ويندوز/ماك: نزّل الـ installer من https://ollama.com/download
# لينكس:
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.1

# أدوات البحث (اختياري)
pip install crawl4ai
```

## إزاي بنستخدمهم مع بعض

1. **الفكرة:** تسأل الموديل المحلي 10 أفكار في موضوع معيّن، وتختار واحدة.
2. **البحث:** لو الموضوع محتاج معلومة أو رقم، تجمعه من SearXNG أو Crawl4AI في `research.md`.
3. **السكريبت:** `generate_script.py` بياخد الموضوع + الملاحظات ويطلع سكريبت مقسوم هوك/جسم/خاتمة.

## القوالب

| الملف | الاستخدام |
|---|---|
| `templates/script_prompt_ar.md` | البرومبت نفسه — عدّل فيه لو عايز نبرة مختلفة |
| `templates/generate_script.py` | سطر أوامر: موضوع → سكريبت |

```bash
python templates/generate_script.py --topic "موضوع الفيديو" --seconds 45 --out out/script.md
```

القوالب مش محتاجة أي مفتاح API: بتكلم Ollama على `http://localhost:11434` بس.
لو عايز موديل مختلف: `--model qwen2.5:7b` أو أي موديل عندك.
