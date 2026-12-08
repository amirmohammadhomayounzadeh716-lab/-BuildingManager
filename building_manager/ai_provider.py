"""Provider adapters for native and OpenAI-compatible chat APIs.

The public request_ai() signature stays backward compatible with older settings.
Each provider owns its URL, authentication, request body and response parser.
"""
import json
import urllib.error
import urllib.parse
import urllib.request

MAX_PROMPT_CHARS = 12000
MAX_RESPONSE_BYTES = 5 * 1024 * 1024
MAX_HISTORY_MESSAGES = 20
ANTHROPIC_VERSION = "2023-06-01"


def _validate_endpoint(endpoint, provider, api_key=""):
    endpoint = (endpoint or "").strip().rstrip("/")
    parsed = urllib.parse.urlsplit(endpoint)
    if not endpoint or parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("آدرس سرویس باید یک URL معتبر با http یا https باشد.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("آدرس سرویس نباید شامل نام کاربری، رمز، query یا fragment باشد.")
    if provider != "local" and parsed.scheme != "https":
        raise ValueError("برای سرویس ابری، آدرس امن HTTPS الزامی است.")
    if api_key and parsed.scheme == "http" and parsed.hostname not in ("localhost", "127.0.0.1", "::1"):
        raise ValueError("ارسال کلید به نشانی HTTP غیرمحلی امن نیست؛ از HTTPS استفاده کنید.")
    return parsed


def _url_for(endpoint, suffix, already=()):
    base = (endpoint or "").rstrip("/")
    if any(base.endswith(item) for item in already):
        return base
    return base + suffix


def _normalize_messages(prompt, messages):
    if messages is None:
        text = str(prompt or "").strip()
        if not text:
            raise ValueError("پیام نمی‌تواند خالی باشد.")
        if len(text) > MAX_PROMPT_CHARS:
            raise ValueError("پیام بیش از حد طولانی است.")
        return [{"role": "user", "content": text}]
    if not isinstance(messages, (list, tuple)) or not messages:
        raise ValueError("تاریخچه گفت‌وگو معتبر نیست.")
    normalized = []
    for item in messages[-MAX_HISTORY_MESSAGES:]:
        if not isinstance(item, dict):
            raise ValueError("ساختار پیام گفت‌وگو معتبر نیست.")
        role, content = item.get("role"), item.get("content")
        if role not in ("system", "user", "assistant") or not isinstance(content, str):
            raise ValueError("ساختار پیام گفت‌وگو معتبر نیست.")
        content = content.strip()
        if not content or len(content) > MAX_PROMPT_CHARS:
            raise ValueError("متن یکی از پیام‌ها خالی یا بیش از حد طولانی است.")
        normalized.append({"role": role, "content": content})
    if not normalized or normalized[-1]["role"] != "user":
        raise ValueError("آخرین پیام گفت‌وگو باید پیام کاربر باشد.")
    return normalized


def _http_json(url, payload, headers, timeout):
    request = urllib.request.Request(
        url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers=headers, method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BYTES:
            raise RuntimeError("پاسخ سرویس بیش از اندازه بزرگ است.")
        return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError("سرویس هوش مصنوعی خطای HTTP {} برگرداند.".format(exc.code)) from None
    except urllib.error.URLError:
        raise RuntimeError("اتصال به سرویس هوش مصنوعی برقرار نشد؛ آدرس و شبکه را بررسی کنید.") from None
    except (TimeoutError, OSError):
        raise RuntimeError("اتصال به سرویس هوش مصنوعی برقرار نشد یا مهلت انتظار تمام شد.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError("پاسخ سرویس هوش مصنوعی معتبر نیست.") from None


def _openai_compatible(endpoint, model, key, messages, timeout, provider):
    parsed = urllib.parse.urlsplit(endpoint)
    path = parsed.path.rstrip("/")
    if not path.endswith("/chat/completions"):
        path = (path + "/chat/completions") if path.endswith("/v1") else (path + "/v1/chat/completions")
    url = urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, path, "", ""))
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    result = _http_json(url, {"model": model, "messages": messages, "temperature": 0.3}, headers, timeout)
    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("ساختار پاسخ سرویس با قالب OpenAI سازگار نیست.") from None
    if isinstance(content, list):
        content = " ".join(
            part.get("text", "") for part in content
            if isinstance(part, dict) and isinstance(part.get("text", ""), str)
        )
    return content


def _anthropic(endpoint, model, key, messages, timeout):
    if not key:
        raise ValueError("برای سرویس Anthropic باید کلید API وارد شود.")
    system_parts = [m["content"] for m in messages if m["role"] == "system"]
    chat = [{"role": m["role"], "content": m["content"]} for m in messages if m["role"] != "system"]
    base = endpoint.rstrip("/")
    if base.endswith("/v1/messages"):
        url = base
    elif base.endswith("/v1"):
        url = base + "/messages"
    else:
        url = base + "/v1/messages"
    headers = {
        "Content-Type": "application/json", "Accept": "application/json",
        "x-api-key": key, "anthropic-version": ANTHROPIC_VERSION,
    }
    payload = {"model": model, "max_tokens": 4096, "messages": chat}
    if system_parts:
        payload["system"] = "\n\n".join(system_parts)
    result = _http_json(url, payload, headers, timeout)
    try:
        content = " ".join(
            block.get("text", "") for block in result["content"]
            if isinstance(block, dict) and block.get("type") == "text"
        )
    except (KeyError, TypeError):
        raise RuntimeError("ساختار پاسخ Anthropic معتبر نیست.") from None
    return content


def _gemini(endpoint, model, key, messages, timeout):
    if not key:
        raise ValueError("برای سرویس Gemini باید کلید API وارد شود.")
    system_parts = [m["content"] for m in messages if m["role"] == "system"]
    contents = []
    for item in messages:
        if item["role"] == "system":
            continue
        contents.append({
            "role": "model" if item["role"] == "assistant" else "user",
            "parts": [{"text": item["content"]}],
        })
    base = endpoint.rstrip("/")
    if base.endswith(":generateContent"):
        url = base + "?key=" + urllib.parse.quote(key, safe="")
    else:
        url = base + "/models/" + urllib.parse.quote(model, safe="") + ":generateContent?key=" + urllib.parse.quote(key, safe="")
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    payload = {"contents": contents, "generationConfig": {"temperature": 0.3}}
    if system_parts:
        payload["systemInstruction"] = {"parts": [{"text": "\n\n".join(system_parts)}]}
    result = _http_json(url, payload, headers, timeout)
    try:
        content = " ".join(
            part.get("text", "") for part in result["candidates"][0]["content"]["parts"]
            if isinstance(part, dict) and isinstance(part.get("text", ""), str)
        )
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("ساختار پاسخ Gemini معتبر نیست.") from None
    return content


def request_ai(prompt, provider="api", endpoint="", model="", api_key="", timeout=90, messages=None):
    """Send a bounded conversation through the selected provider-specific adapter."""
    provider = str(provider or "api").strip().lower()
    aliases = {
        "api": "openai_compatible", "local": "openai_compatible",
        "openai": "openai_compatible", "openrouter": "openai_compatible",
        "deepseek": "openai_compatible", "groq": "openai_compatible",
    }
    adapter = aliases.get(provider, provider)
    if adapter not in ("openai_compatible", "anthropic", "gemini"):
        raise ValueError("ارائه‌دهنده هوش مصنوعی پشتیبانی نمی‌شود.")
    if not str(model or "").strip():
        raise ValueError("نام مدل باید مشخص باشد.")
    key = (api_key or "").strip()
    if provider not in ("local",) and not key:
        raise ValueError("برای سرویس ابری باید کلید API وارد شود.")
    _validate_endpoint(endpoint, "local" if provider == "local" else adapter, key)
    outgoing = _normalize_messages(prompt, messages)
    try:
        timeout = max(1, min(int(timeout), 300))
    except (TypeError, ValueError):
        timeout = 90
    if adapter == "anthropic":
        content = _anthropic(endpoint, model.strip(), key, outgoing, timeout)
    elif adapter == "gemini":
        content = _gemini(endpoint, model.strip(), key, outgoing, timeout)
    else:
        content = _openai_compatible(endpoint, model.strip(), key, outgoing, timeout, provider)
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("سرویس پاسخی متنی برنگرداند.")
    return content.strip()
