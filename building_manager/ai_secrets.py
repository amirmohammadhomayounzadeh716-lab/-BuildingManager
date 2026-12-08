"""Secure local storage for the optional AI API credential.

On Windows the credential is protected with the current user's DPAPI.
The encrypted blob is stored outside SQLite in BuildingManagerData.
"""
import ctypes
import os
import tempfile

_SECRET_PATH = os.path.join(
    os.path.expanduser("~"), "BuildingManagerData", "ai_credentials.dat"
)


class _DATA_BLOB(ctypes.Structure):
    _fields_ = [
        ("cbData", ctypes.c_uint32),
        ("pbData", ctypes.POINTER(ctypes.c_ubyte)),
    ]


def _blob(data):
    buffer = ctypes.create_string_buffer(data)
    return _DATA_BLOB(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_ubyte))), buffer


def _protect_windows(data, decrypt=False):
    if os.name != "nt":
        raise OSError("Windows DPAPI is unavailable on this platform.")
    crypt32 = ctypes.windll.crypt32
    kernel32 = ctypes.windll.kernel32
    crypt32.CryptProtectData.argtypes = [
        ctypes.POINTER(_DATA_BLOB), ctypes.c_wchar_p,
        ctypes.POINTER(_DATA_BLOB), ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_uint32, ctypes.POINTER(_DATA_BLOB)
    ]
    crypt32.CryptProtectData.restype = ctypes.c_int
    crypt32.CryptUnprotectData.argtypes = [
        ctypes.POINTER(_DATA_BLOB), ctypes.POINTER(ctypes.c_wchar_p),
        ctypes.POINTER(_DATA_BLOB), ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_uint32, ctypes.POINTER(_DATA_BLOB)
    ]
    crypt32.CryptUnprotectData.restype = ctypes.c_int
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    kernel32.LocalFree.restype = ctypes.c_void_p
    source, source_buffer = _blob(data)
    target = _DATA_BLOB()
    description = ctypes.c_wchar_p()
    flags = 0x1  # CRYPTPROTECT_UI_FORBIDDEN
    if decrypt:
        ok = crypt32.CryptUnprotectData(
            ctypes.byref(source), ctypes.byref(description), None, None, None,
            flags, ctypes.byref(target)
        )
    else:
        ok = crypt32.CryptProtectData(
            ctypes.byref(source), ctypes.c_wchar_p("BuildingManager AI API key"), None, None, None,
            flags, ctypes.byref(target)
        )
    if not ok:
        raise ctypes.WinError()
    try:
        return ctypes.string_at(target.pbData, target.cbData)
    finally:
        if target.pbData:
            kernel32.LocalFree(target.pbData)
        if description:
            kernel32.LocalFree(description)


def load_api_key():
    """Load the current user's protected API key; return empty if not configured."""
    try:
        with open(_SECRET_PATH, "rb") as stream:
            stored = stream.read(1024 * 1024)
        if not stored:
            return ""
        if os.name == "nt":
            raw = _protect_windows(stored, decrypt=True)
        else:
            raw = stored
        return raw.decode("utf-8").strip()
    except (OSError, UnicodeError, ValueError):
        return ""


def save_api_key(api_key):
    """Persist a key outside SQLite, using Windows DPAPI where available."""
    value = (api_key or "").strip()
    if not value:
        try:
            os.remove(_SECRET_PATH)
        except FileNotFoundError:
            pass
        return
    os.makedirs(os.path.dirname(_SECRET_PATH), exist_ok=True)
    raw = value.encode("utf-8")
    stored = _protect_windows(raw) if os.name == "nt" else raw
    fd, temporary = tempfile.mkstemp(
        prefix="ai_credentials_", dir=os.path.dirname(_SECRET_PATH)
    )
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(stored)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.chmod(temporary, 0o600)
        except OSError:
            pass
        os.replace(temporary, _SECRET_PATH)
        try:
            os.chmod(_SECRET_PATH, 0o600)
        except OSError:
            pass
    finally:
        try:
            if os.path.exists(temporary):
                os.remove(temporary)
        except OSError:
            pass


# A separate credential is used by speech-to-text and text-to-speech services.
_VOICE_SECRET_PATH = os.path.join(
    os.path.expanduser("~"), "BuildingManagerData", "ai_voice_credentials.dat"
)


def _load_protected_secret(path):
    try:
        with open(path, "rb") as stream:
            stored = stream.read(1024 * 1024)
        if not stored:
            return ""
        raw = _protect_windows(stored, decrypt=True) if os.name == "nt" else stored
        return raw.decode("utf-8").strip()
    except (OSError, UnicodeError, ValueError):
        return ""


def _save_protected_secret(path, value):
    value = (value or "").strip()
    if not value:
        try:
            os.remove(path)
        except FileNotFoundError:
            pass
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = value.encode("utf-8")
    stored = _protect_windows(raw) if os.name == "nt" else raw
    fd, temporary = tempfile.mkstemp(prefix="ai_voice_credentials_", dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(stored)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.chmod(temporary, 0o600)
        except OSError:
            pass
        os.replace(temporary, path)
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass
    finally:
        try:
            if os.path.exists(temporary):
                os.remove(temporary)
        except OSError:
            pass


def load_voice_api_key():
    """Load the separately protected speech-service credential."""
    return _load_protected_secret(_VOICE_SECRET_PATH)


def save_voice_api_key(api_key):
    """Persist the speech-service credential separately from the chat key."""
    _save_protected_secret(_VOICE_SECRET_PATH, api_key)
