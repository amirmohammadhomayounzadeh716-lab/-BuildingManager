"""Optional OpenAI-compatible AI provider client using only Python standard library."""
import json
import urllib.error
import urllib.request

def request_ai(prompt, provider="api", endpoint="", model="", api_key="", timeout=90):
    if provider not in ("api", "local"): raise ValueError("نوع سرویس هوش مصنوعی معتبر نیست.")
    endpoint = (endpoint or "").strip().rstrip("/")
    model = (model or "").strip()
    if not endpoint or not model: raise ValueError("آدرس سرویس و نام مدل باید مشخص باشند.")
    if provider == "api" and not api_key: raise ValueError("برای سرویس ابری باید کلید API وارد شود.")
    if endpoint.endswith("/chat/completions"): url = endpoint
    elif endpoint.endswith("/v1"): url = endpoint + "/chat/completions"
    else: url = endpoint + "/v1/chat/completions"
    payload = {"model": model, "messages": [{"role": "user", "content": str(prompt)}], "temperature": 0.3}
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if api_key: headers["Authorization"] = "Bearer " + api_key
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response: result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read(2048).decode("utf-8", errors="replace")
        raise RuntimeError("خطای سرویس هوش مصنوعی (HTTP {}): {}".format(exc.code, detail)) from None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise RuntimeError("اتصال به سرویس هوش مصنوعی برقرار نشد: {}".format(exc)) from None
    except (UnicodeDecodeError, json.JSONDecodeError): raise RuntimeError("پاسخ سرویس هوش مصنوعی معتبر نیست.") from None
    try: content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError): raise RuntimeError("ساختار پاسخ سرویس با قالب OpenAI سازگار نیست.") from None
    if isinstance(content, list): content = " ".join(part.get("text", "") for part in content if isinstance(part, dict))
    return str(content).strip()