#!/usr/bin/env python3
"""يولّد سكريبت فيديو من موضوع واحد باستخدام Ollama المحلي.

الاستخدام:
    python generate_script.py --topic "ليه القطط بتخاف من الخيار" --seconds 45 --out out/script.md

المتطلبات: Ollama شغال على http://localhost:11434 وموديل متحمّل (مثال: ollama pull llama3.1).
مفيش أي مفاتيح ولا حسابات ولا اتصال بخدمة مدفوعة.
"""
import argparse
import json
import os
import pathlib
import urllib.error
import urllib.request

PROMPT_FILE = pathlib.Path(__file__).with_name("script_prompt_ar.md")
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.1")
DEFAULT_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")


def load_prompt(topic, seconds, audience, style):
    text = PROMPT_FILE.read_text(encoding="utf-8")
    return (
        text.replace("{{TOPIC}}", topic)
        .replace("{{SECONDS}}", str(seconds))
        .replace("{{AUDIENCE}}", audience)
        .replace("{{STYLE}}", style)
    )


def call_ollama(prompt, model, host):
    payload = json.dumps(
        {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.8}}
    ).encode("utf-8")
    req = urllib.request.Request(
        host.rstrip("/") + "/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            return json.loads(resp.read().decode("utf-8"))["response"].strip()
    except urllib.error.URLError as exc:
        raise SystemExit(
            f"مش قادر أوصل لـ Ollama على {host}. شغّله الأول: ollama serve\n({exc})"
        )


def main():
    p = argparse.ArgumentParser(description="سكريبت فيديو من موديل محلي")
    p.add_argument("--topic", required=True, help="موضوع الفيديو")
    p.add_argument("--seconds", type=int, default=45, help="طول الفيديو بالثواني")
    p.add_argument("--audience", default="جمهور مصري عام")
    p.add_argument("--style", default="مصري بسيط وسريع")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--host", default=DEFAULT_HOST)
    p.add_argument("--out", default="out/script.md")
    args = p.parse_args()

    prompt = load_prompt(args.topic, args.seconds, args.audience, args.style)
    script = call_ollama(prompt, args.model, args.host)

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(script + "\n", encoding="utf-8")
    print(f"اتكتب: {out}  ({len(script.split())} كلمة)")


if __name__ == "__main__":
    main()
