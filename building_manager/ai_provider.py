"""Optional OpenAI-compatible chat-completions client.

Only messages explicitly passed by the caller are transmitted. This module
never reads BuildingManager application state or its database.
"""
import json
import urllib.error
import urllib.parse
import urllib.request

MAX_PROMPT_CHARS = 12000
MAX_RESPONSE_BYTES = 5 * 1024 * 1024
MAX_HISTORY_MESSAGES = 20


def _completion_url(endpoint, provider, api_key=""):
    endpoint = (endpoint or "").strip().rstrip("/")
    if not endpoint:
        raise ValueError("آدرس سرویس باید مشخص باشد.")
    parsed = urllib.parse.urlsplit(endpoint)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("آدرس سرویس باید یک URL معتبر با http یا https باشد.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("آدرس سرویس نباید شامل نام کاربری، رمز، query یا fragment باشد.")
    if provider == "api" and parsed.scheme != "https":
        raise ValueError("برای سرویس ابری، آدرس امن HTTPS الزامی است.")
    if api_key and parsed.scheme == "http" and parsed.hostname not in ("localhost", "127.0.0.1", "::1"):
        raise ValueError("ارسال کلید به نشانی HTTP غیرمحلی امن نیست؛ از HTTPS استفاده کنید.")
    path = parsed.path.rstrip("/")
    if path.endswith("/chat/completions"):
        pass
    elif path.endswith("/v1"):
        path += "/chat/completions"
    else:
        path += "/v1/chat/completions"
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, path, "", ""))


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


def request_ai(prompt, provider="api", endpoint="", model="", api_key="", timeout=90, messages=None):
    """Send an explicit prompt or bounded chat history to an OpenAI-compatible endpoint."""
    if provider not in ("api", "local"):
        raise ValueError("نوع سرویس هوش مصنوعی معتبر نیست.")
    model = (model or "").strip()
    if not model:
        raise ValueError("نام مدل باید مشخص باشد.")
    api_key = (api_key or "").strip()
    if provider == "api" and not api_key:
        raise ValueError("برای سرویس ابری باید کلید API وارد شود.")
    url = _completion_url(endpoint, provider, api_key)
    outgoing = _normalize_messages(prompt, messages)
    try:
        timeout = max(1, min(int(timeout), 300))
    except (TypeError, ValueError):
        timeout = 90
    payload = {"model": model, "messages": outgoing, "temperature": 0.3}
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if api_key:
        headers["Authorization"] = "Bearer " + api_key
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                                 headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BYTES:
            raise RuntimeError("پاسخ سرویس بیش از اندازه بزرگ است.")
        result = json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # Never include the response body: providers may echo request details or secrets.
        raise RuntimeError("سرویس هوش مصنوعی خطای HTTP {} برگرداند.".format(exc.code)) from None
    except urllib.error.URLError:
        raise RuntimeError("اتصال به سرویس هوش مصنوعی برقرار نشد؛ آدرس و شبکه را بررسی کنید.") from None
    except (TimeoutError, OSError):
        raise RuntimeError("اتصال به سرویس هوش مصنوعی برقرار نشد یا مهلت انتظار تمام شد.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError("پاسخ سرویس هوش مصنوعی معتبر نیست.") from None
    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("ساختار پاسخ سرویس با قالب OpenAI سازگار نیست.") from None
    if isinstance(content, list):
        content = " ".join(part.get("text", "") for part in content
                           if isinstance(part, dict) and isinstance(part.get("text", ""), str))
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("سرویس پاسخی متنی برنگرداند.")
    return content.strip()