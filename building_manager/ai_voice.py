"""Optional microphone capture, speech-to-text and text-to-speech helpers.

Audio dependencies are imported lazily. Chat remains usable when they are absent.
The speech endpoints are OpenAI-compatible and configured independently from chat.
"""
import io
import json
import urllib.error
import urllib.parse
import urllib.request
import wave


def _audio_library():
    try:
        import numpy
        import sounddevice
    except ImportError:
        raise RuntimeError(
            "برای استفاده از میکروفون و پخش صدا، بسته‌های اختیاری numpy و sounddevice را نصب کنید."
        ) from None
    return numpy, sounddevice


def record_wav(duration=6, sample_rate=16000):
    """Record a short mono PCM WAV clip from the default microphone."""
    numpy, sounddevice = _audio_library()
    try:
        frames = sounddevice.rec(
            int(float(duration) * sample_rate), samplerate=sample_rate,
            channels=1, dtype="int16",
        )
        sounddevice.wait()
    except Exception:
        raise RuntimeError("ضبط صدا انجام نشد؛ میکروفون و مجوز دسترسی را بررسی کنید.") from None
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(frames.tobytes())
    return buffer.getvalue()


def _endpoint(base, suffix):
    base = (base or "").strip().rstrip("/")
    if not base:
        raise ValueError("آدرس سرویس صوتی مشخص نشده است.")
    parsed = urllib.parse.urlsplit(base)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("آدرس سرویس صوتی باید یک URL امن HTTPS معتبر باشد.")
    if base.endswith(suffix):
        return base
    if base.endswith("/v1"):
        return base + suffix
    return base + "/v1" + suffix


def transcribe_wav(audio_bytes, endpoint, model, api_key, timeout=90):
    """Transcribe WAV bytes using an OpenAI-compatible audio/transcriptions endpoint."""
    if not api_key:
        raise ValueError("برای تبدیل گفتار به متن باید کلید API صوتی وارد شود.")
    url = _endpoint(endpoint, "/audio/transcriptions")
    boundary = "----BuildingManagerAudioBoundary"
    chunks = [
        "--" + boundary,
        'Content-Disposition: form-data; name="model"',
        "",
        str(model or "whisper-1"),
        "--" + boundary,
        'Content-Disposition: form-data; name="file"; filename="recording.wav"',
        "Content-Type: audio/wav",
        "",
    ]
    prefix = ("\r\n".join(chunks) + "\r\n").encode("utf-8")
    body = prefix + audio_bytes + ("\r\n--" + boundary + "--\r\n").encode("ascii")
    request = urllib.request.Request(
        url, data=body,
        headers={"Authorization": "Bearer " + api_key,
                 "Content-Type": "multipart/form-data; boundary=" + boundary},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(2 * 1024 * 1024)
        result = json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError("سرویس تبدیل گفتار خطای HTTP {} برگرداند.".format(exc.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise RuntimeError("ارتباط با سرویس تبدیل گفتار برقرار نشد.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError("پاسخ سرویس تبدیل گفتار معتبر نیست.") from None
    text = result.get("text") if isinstance(result, dict) else None
    if not isinstance(text, str) or not text.strip():
        raise RuntimeError("متنی از صدای ضبط‌شده تشخیص داده نشد.")
    return text.strip()


def speak_text(text, endpoint, model, voice, api_key, timeout=90):
    """Synthesize speech as WAV and play it through the default output device."""
    if not api_key:
        raise ValueError("برای پاسخ صوتی باید کلید API صوتی وارد شود.")
    url = _endpoint(endpoint, "/audio/speech")
    payload = {
        "model": model or "tts-1",
        "input": str(text)[:12000],
        "voice": voice or "alloy",
        "response_format": "wav",
    }
    request = urllib.request.Request(
        url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            audio = response.read(20 * 1024 * 1024)
    except urllib.error.HTTPError as exc:
        raise RuntimeError("سرویس تولید صدا خطای HTTP {} برگرداند.".format(exc.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise RuntimeError("ارتباط با سرویس تولید صدا برقرار نشد.") from None
    numpy, sounddevice = _audio_library()
    try:
        with wave.open(io.BytesIO(audio), "rb") as wav:
            sample_rate = wav.getframerate()
            channels = wav.getnchannels()
            width = wav.getsampwidth()
            frames = wav.readframes(wav.getnframes())
        if width != 2 or channels not in (1, 2):
            raise ValueError("unsupported wav format")
        samples = numpy.frombuffer(frames, dtype=numpy.int16)
        if channels > 1:
            samples = samples.reshape((-1, channels))
        sounddevice.play(samples, sample_rate)
        sounddevice.wait()
    except Exception:
        raise RuntimeError("پخش پاسخ صوتی انجام نشد؛ قالب صدای دریافتی پشتیبانی نمی‌شود.") from None
