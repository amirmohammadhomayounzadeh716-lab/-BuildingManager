"""Context-aware, user-configurable keyboard shortcuts for BuildingManager."""
import json

DEFAULT_SHORTCUTS = {
    "copy": "Ctrl+C", "cut": "Ctrl+X", "paste": "Ctrl+V", "select_all": "Ctrl+A",
    "undo": "Ctrl+Z", "redo": "Ctrl+Y", "save": "Ctrl+S", "add_new": "Ctrl+N", "find": "Ctrl+F",
    "export_pdf": "Ctrl+P", "export_excel": "Ctrl+E", "help": "F1", "refresh": "F5",
    "cancel": "Escape", "go_dashboard": "Ctrl+1", "go_month": "Ctrl+2",
    "go_units": "Ctrl+3", "go_debtors": "Ctrl+4", "go_settings": "Ctrl+5",
    "open_selected": "Enter", "edit_selected": "F2", "delete_selected": "Delete",
    "add_unit": "Ctrl+Shift+N", "add_payment": "Ctrl+Shift+P",
    "add_expense": "Ctrl+Shift+C", "add_income": "Ctrl+Shift+I",
    "ai_send": "Ctrl+Return", "ai_new_chat": "Ctrl+Alt+N",
    "ai_focus_input": "Ctrl+Alt+L", "ai_stop": "Ctrl+Alt+Backspace",
    "ai_read_answer": "Ctrl+Alt+R", "ai_microphone": "Ctrl+Alt+M",
}
SHORTCUT_ORDER = tuple(DEFAULT_SHORTCUTS)
SHORTCUT_LABELS = {
    "copy": "کپی", "cut": "برش", "paste": "پیست", "select_all": "انتخاب همه",
    "undo": "بازگشت به عملیات قبلی", "redo": "انجام دوباره عملیات",
    "save": "ذخیره فرم یا تنظیمات", "add_new": "افزودن مورد جدید در صفحه فعلی",
    "find": "رفتن به جست‌وجوی جدول",
    "export_pdf": "خروجی PDF", "export_excel": "خروجی Excel",
    "help": "راهنمای استفاده", "refresh": "تازه‌سازی صفحه",
    "cancel": "لغو یا بستن پنجره", "go_dashboard": "رفتن به داشبورد",
    "go_month": "رفتن به ثبت ماهانه", "go_units": "رفتن به مدیریت واحدها",
    "go_debtors": "رفتن به بدهکاران", "go_settings": "رفتن به تنظیمات",
    "open_selected": "باز کردن مورد انتخاب‌شده",
    "edit_selected": "ویرایش مورد انتخاب‌شده",
    "delete_selected": "حذف مورد انتخاب‌شده", "add_unit": "افزودن واحد",
    "add_payment": "ثبت پرداخت جدید", "add_expense": "ثبت هزینه جدید",
    "add_income": "ثبت درآمد جدید",
    "ai_send": "ارسال پیام در پنجره هوش مصنوعی",
    "ai_new_chat": "گفت‌وگوی جدید در پنجره هوش مصنوعی",
    "ai_focus_input": "رفتن به کادر پیام هوش مصنوعی",
    "ai_stop": "توقف اجرای هوش مصنوعی",
    "ai_read_answer": "پخش صوتی آخرین پاسخ هوش مصنوعی",
    "ai_microphone": "شروع ضبط میکروفون در پنجره هوش مصنوعی",
}
DEFAULT_CLIPBOARD_ACTIONS = {
    "<Control-c>": "copy", "<Control-x>": "cut",
    "<Control-v>": "paste", "<Control-a>": "select_all",
}


def normalize_shortcut(value):
    """Return a canonical key such as Ctrl+Shift+P, or an empty string."""
    if value is None:
        return ""
    parts = [part.strip() for part in str(value).strip().split("+") if part.strip()]
    if not parts:
        return ""
    modifiers, key = set(), None
    aliases = {
        "ctrl": "Ctrl", "control": "Ctrl", "alt": "Alt", "option": "Alt",
        "shift": "Shift", "esc": "Escape", "return": "Enter",
        "prior": "PageUp", "next": "PageDown", "space": "Space",
        "backspace": "Backspace",
    }
    for part in parts:
        lower = part.lower()
        if lower in ("ctrl", "control", "alt", "option", "shift"):
            modifiers.add(aliases[lower])
        elif key is None:
            key = aliases.get(lower, part.upper() if len(part) == 1 else part)
        else:
            return ""
    if not key or key.lower() in {
        "control_l", "control_r", "shift_l", "shift_r", "alt_l", "alt_r"
    }:
        return ""
    ordered = [name for name in ("Ctrl", "Alt", "Shift") if name in modifiers]
    return "+".join(ordered + [key])


def to_tk_sequence(shortcut):
    """Convert a canonical shortcut to a Tk binding sequence."""
    normalized = normalize_shortcut(shortcut)
    if not normalized:
        return ""
    parts = normalized.split("+")
    key = parts[-1]
    modifiers = {"Ctrl": "Control", "Alt": "Alt", "Shift": "Shift"}
    tk_parts = [modifiers[item] for item in parts[:-1]]
    if len(key) == 1:
        key = key.lower()
    else:
        key = {"Enter": "Return", "PageUp": "Prior",
               "PageDown": "Next", "Space": "space",
               "Backspace": "BackSpace"}.get(key, key)
    tk_parts.append(key)
    return "<" + "-".join(tk_parts) + ">"


def event_to_shortcut(event):
    """Build a canonical shortcut from a Tk key event."""
    key = str(getattr(event, "keysym", "") or "")
    if not key or key.lower() in {
        "shift_l", "shift_r", "control_l", "control_r",
        "alt_l", "alt_r", "meta_l", "meta_r",
    }:
        return ""
    key = {
        "Return": "Enter", "Prior": "PageUp", "Next": "PageDown",
        "space": "Space", "BackSpace": "Backspace",
    }.get(key, key.upper() if len(key) == 1 else key)
    state = int(getattr(event, "state", 0) or 0)
    modifiers = []
    if state & 0x0004:
        modifiers.append("Ctrl")
    if state & 0x0008:
        modifiers.append("Alt")
    if state & 0x0001:
        modifiers.append("Shift")
    return normalize_shortcut("+".join(modifiers + [key]))


def load_shortcuts(raw):
    """Load stored shortcuts, filling missing/invalid entries with defaults."""
    try:
        stored = json.loads(raw) if raw else {}
    except (TypeError, ValueError):
        stored = {}
    if not isinstance(stored, dict):
        stored = {}
    result = {}
    for action, default in DEFAULT_SHORTCUTS.items():
        value = stored.get(action, default)
        result[action] = "" if value == "" else (normalize_shortcut(value) or default)
    return result


def validate_shortcuts(shortcuts):
    """Return a duplicate tuple (shortcut, first_action, second_action), or None."""
    used = {}
    for action in SHORTCUT_ORDER:
        shortcut = normalize_shortcut(shortcuts.get(action, ""))
        if not shortcut:
            continue
        if shortcut in used:
            return shortcut, used[shortcut], action
        used[shortcut] = action
    return None
