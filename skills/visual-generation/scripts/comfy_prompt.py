#!/usr/bin/env python3
"""تشغيل workflow من ComfyUI بالكود وتنزيل الناتج.

الخطوات:
  1) في ComfyUI: Workflow → Export (API) واحفظ الملف، مثال: workflow_api.json
  2) python comfy_prompt.py workflow_api.json --out images/

ملاحظات:
  - ComfyUI لازم يكون شغال (الافتراضي http://127.0.0.1:8188).
  - أسماء الموديلات والصور جوه الـ workflow لازم تكون موجودة عندك بنفس الأسماء.
"""
import argparse
import json
import pathlib
import time
import urllib.request
import uuid


def post_json(host, path, payload):
    req = urllib.request.Request(
        host + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_json(host, path):
    with urllib.request.urlopen(host + path, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    p = argparse.ArgumentParser(description="ComfyUI من سطر الأوامر")
    p.add_argument("workflow", help="ملف workflow متصدّر بصيغة API")
    p.add_argument("--host", default="http://127.0.0.1:8188")
    p.add_argument("--out", default="out")
    p.add_argument("--timeout", type=int, default=900, help="أقصى وقت انتظار بالثواني")
    args = p.parse_args()

    workflow = json.loads(pathlib.Path(args.workflow).read_text(encoding="utf-8"))
    prompt_id = post_json(args.host, "/prompt", {"prompt": workflow, "client_id": str(uuid.uuid4())})["prompt_id"]
    print("اتشغّل:", prompt_id)

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    waited = 0
    while waited < args.timeout:
        time.sleep(3)
        waited += 3
        history = get_json(args.host, f"/history/{prompt_id}")
        if prompt_id not in history:
            print("لسه شغال...", waited, "ث")
            continue
        for node_out in history[prompt_id].get("outputs", {}).values():
            for img in node_out.get("images", []):
                url = (
                    f"{args.host}/view?filename={img['filename']}"
                    f"&subfolder={img.get('subfolder', '')}&type={img.get('type', 'output')}"
                )
                with urllib.request.urlopen(url, timeout=120) as resp:
                    data = resp.read()
                target = out / img["filename"]
                target.write_bytes(data)
                print("نزلت:", target)
        return
    raise SystemExit("خلص الوقت والمخرج لسه مجاش. شوف واجهة ComfyUI.")


if __name__ == "__main__":
    main()
