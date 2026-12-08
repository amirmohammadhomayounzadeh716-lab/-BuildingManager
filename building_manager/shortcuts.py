"""Context-aware, user-configurable keyboard shortcuts for BuildingManager."""
import json
import os
import tkinter as tk

SHORTCUT_DEFINITIONS = (
    ("dashboard", "رفتن به داشبورد", "ناوبری", "Ctrl+1"),
    ("month_page", "رفتن به ثبت ماهانه", "ناوبری", "Ctrl+2"),
    ("units_page", "رفتن به واحدها", "ناوبری", "Ctrl+3"),
    ("debtors_page", "رفتن به بدهکاران", "ناوبری", "Ctrl+4"),
    ("settings_page", "رفتن به تنظیمات", "ناوبری", "Ctrl+5"),
    ("help_page", "راهنما", "عمومی", "F1"),
    ("refresh", "تازه‌سازی صفحه", "عمومی", "F5"),
    ("focus_search", "رفتن به کادر جست‌وجو", "عمومی", "Ctrl+F"),
    ("add_new", "افزودن مورد جدید", "عملیات", "Ctrl+N"),
    ("save_settings", "ذخیره تنظیمات", "عملیات", "Ctrl+S"),
    ("print_pdf", "تهیه گزارش PDF", "گزارش‌ها", "Ctrl+P"),
    ("export_excel", "خروجی Excel ماهانه", "گزارش‌ها", "Ctrl+E"),
    ("edit_selected", "ویرایش مورد انتخاب‌شده", "عملیات", "F2"),
    ("delete_selected", "حذف مورد انتخاب‌شده", "عملیات", "Delete"),
    ("open_selected", "باز کردن مورد انتخاب‌شده", "عملیات", "Enter"),
    ("previous_month", "رفتن به ماه قبل", "ثبت ماهانه", "Alt+Left"),
    ("next_month", "رفتن به ماه بعد", "ثبت ماهانه", "Alt+Right"),
    ("copy", "کپی", "کلیپ‌بورد", "Ctrl+C"),
    ("cut", "برش", "کلیپ‌بورد", "Ctrl+X"),
    ("paste", "چسباندن", "کلیپ‌بورد", "Ctrl+V"),
    ("select_all", "انتخاب همه", "کلیپ‌بورد", "Ctrl+A"),
    ("close_window", "بستن پنجره فرعی", "عمومی", "Esc"),
)
DEFAULT_SHORTCUTS = {item[0]: item[3] for item in SHORTCUT_DEFINITIONS}
CLIPBOARD_ACTIONS = frozenset(("copy", "cut", "paste", "select_all"))


def normalize_shortcut(value):
    if value is None:
        return None
    parts = [part.strip() for part in str(value).split("+") if part.strip()]
    if not parts:
        return None
    aliases = {
        "control": "Ctrl", "ctrl": "Ctrl", "shift": "Shift",
        "alt": "Alt", "option": "Alt", "escape": "Esc", "esc": "Esc",
        "return": "Enter", "enter": "Enter", "prior": "PageUp",
        "next": "PageDown", "space": "Space", "backspace": "Backspace",
        "delete": "Delete", "insert": "Insert", "left": "Left",
        "right": "Right", "up": "Up", "down": "Down",
    }
    modifiers, key = [], None
    for part in parts:
        lowered = part.lower()
        canonical = aliases.get(lowered, part.upper() if len(part) == 1 else part)
        if canonical in ("Ctrl", "Shift", "Alt"):
            if canonical not in modifiers:
                modifiers.append(canonical)
        else:
            key = canonical
    if key is None:
        return None
    ordered = [modifier for modifier in ("Ctrl", "Alt", "Shift") if modifier in modifiers]
    return "+".join(ordered + [key])


def event_to_shortcut(event):
    keysym = str(getattr(event, "keysym", "") or "")
    # On Windows, use the physical virtual-key code for Latin letter/digit keys.
    # This keeps defaults such as Ctrl+S working while the Persian input layout is active.
    if os.name == "nt":
        try:
            keycode = int(getattr(event, "keycode", 0) or 0)
            if 65 <= keycode <= 90 or 48 <= keycode <= 57:
                keysym = chr(keycode)
            elif keycode == 13:
                keysym = "Return"
            elif keycode == 27:
                keysym = "Escape"
            elif keycode == 46:
                keysym = "Delete"
            elif keycode == 45:
                keysym = "Insert"
            elif keycode == 36:
                keysym = "Home"
            elif keycode == 35:
                keysym = "End"
            elif keycode == 37:
                keysym = "Left"
            elif keycode == 38:
                keysym = "Up"
            elif keycode == 39:
                keysym = "Right"
            elif keycode == 40:
                keysym = "Down"
            elif 112 <= keycode <= 135:
                keysym = "F" + str(keycode - 111)
        except (TypeError, ValueError):
            pass
    if not keysym or keysym in {
        "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R",
        "Meta_L", "Meta_R", "Super_L", "Super_R", "Caps_Lock",
    }:
        return None
    state = int(getattr(event, "state", 0) or 0)
    modifiers = []
    if state & 0x4:
        modifiers.append("Ctrl")
    if state & (0x8 | 0x20000):
        modifiers.append("Alt")
    if state & 0x1:
        modifiers.append("Shift")
    aliases = {
        "Escape": "Esc", "Return": "Enter", "KP_Enter": "Enter",
        "Prior": "PageUp", "Next": "PageDown", "space": "Space",
        "BackSpace": "Backspace", "Delete": "Delete", "Insert": "Insert",
        "Left": "Left", "Right": "Right", "Up": "Up", "Down": "Down",
        "Home": "Home", "End": "End", "Tab": "Tab",
    }
    key = aliases.get(keysym, keysym.upper() if len(keysym) == 1 else keysym)
    return normalize_shortcut("+".join(modifiers + [key]))


class ShortcutManager:
    def __init__(self, app, saved=None):
        self.app = app
        self.bindings = dict(DEFAULT_SHORTCUTS)
        try:
            loaded = json.loads(saved) if isinstance(saved, str) and saved.strip() else saved
            if isinstance(loaded, dict):
                used = set()
                for action in DEFAULT_SHORTCUTS:
                    candidate = normalize_shortcut(loaded.get(action, DEFAULT_SHORTCUTS[action]))
                    if candidate and candidate in used:
                        candidate = normalize_shortcut(DEFAULT_SHORTCUTS[action])
                    if candidate and candidate in used:
                        candidate = None
                    self.bindings[action] = candidate
                    if candidate:
                        used.add(candidate)
        except (TypeError, ValueError, json.JSONDecodeError):
            pass
        self.tag = "BuildingManagerShortcutKeys"
        self.app.bind_class(self.tag, "<KeyPress>", self.handle_widget_key)
        self.app.bind_all("<KeyPress>", self.handle_global_key, add="+")
        self.app.bind_all("<FocusIn>", self.attach_widget, add="+")

    @staticmethod
    def shortcut_from_event(event):
        return event_to_shortcut(event)

    def attach_widget(self, event):
        try:
            widget = event.widget
            if widget.winfo_exists():
                tags = widget.bindtags()
                if self.tag not in tags:
                    widget.bindtags((tags[0], self.tag, *tags[1:]))
        except (tk.TclError, AttributeError):
            pass

    def action_for_event(self, event):
        pressed = event_to_shortcut(event)
        if not pressed:
            return None
        return next((action for action, shortcut in self.bindings.items()
                     if shortcut and normalize_shortcut(shortcut) == pressed), None)

    def handle_widget_key(self, event):
        action = self.action_for_event(event)
        if action in CLIPBOARD_ACTIONS and self.app._clipboard_action_on(event.widget, action):
            return "break"
        return None

    def handle_global_key(self, event):
        if getattr(self.app, "_shortcut_capture_window", None) is not None:
            return None
        action = self.action_for_event(event)
        if action is None or action in CLIPBOARD_ACTIONS:
            return None
        try:
            focus = self.app.focus_get()
            active_top = focus.winfo_toplevel() if focus is not None else self.app
            if action == "close_window":
                if active_top is not self.app:
                    active_top.destroy()
                    return "break"
                return None
            if active_top is not self.app:
                return None
            if self._is_editable_control(focus) and action != "save_settings":
                return None
        except (tk.TclError, AttributeError):
            return None
        return "break" if self._dispatch(action) else None

    @staticmethod
    def _is_editable_control(widget):
        if widget is None:
            return False
        try:
            cls = widget.winfo_class()
            state = str(widget.cget("state")) if "state" in widget.keys() else "normal"
            return cls in {"Entry", "TEntry", "Text", "TCombobox", "TSpinbox", "Spinbox"} and state not in {
                "disabled", "readonly"
            }
        except (tk.TclError, AttributeError):
            return False

    def _walk(self, widget):
        try:
            children = widget.winfo_children()
        except tk.TclError:
            return
        for child in children:
            yield child
            yield from self._walk(child)

    def current_table(self):
        for widget in self._walk(self.app.content):
            if hasattr(widget, "tree") and hasattr(widget, "selected") and hasattr(widget, "rows_fn"):
                return widget
        return None

    def _dispatch(self, action):
        app = self.app
        if action == "dashboard":
            app.show("dashboard")
        elif action == "month_page":
            app.show("month")
        elif action == "units_page":
            app.show("units")
        elif action == "debtors_page":
            app.show("debtors")
        elif action == "settings_page":
            app.show("settings")
        elif action == "help_page":
            app.show("help")
        elif action == "refresh":
            if app.page in ("settings", "help"):
                return False
            app.render()
        elif action == "focus_search":
            table = self.current_table()
            if table is None:
                return False
            for widget in self._walk(table):
                try:
                    if widget.winfo_class() in ("Entry", "TEntry"):
                        widget.focus_set()
                        return True
                except tk.TclError:
                    pass
            return False
        elif action == "add_new":
            if app.page == "units":
                app.unit_dialog(None)
            elif app.page == "month":
                editors = {"payments": app.payment_dialog, "expenses": app.expense_dialog,
                           "incomes": app.income_dialog}
                editor = editors.get(app.tab)
                if editor is None:
                    return False
                editor(None)
            else:
                return False
        elif action == "save_settings":
            callback = getattr(app, "_settings_save_callback", None)
            if app.page != "settings" or not callable(callback):
                return False
            callback()
        elif action == "print_pdf":
            if app.page == "month":
                app.pdf_month_report()
            elif app.page == "debtors":
                app.pdf_debtors(app.debt_kind)
            else:
                return False
        elif action == "export_excel":
            if app.page == "month":
                app.excel_month()
            else:
                return False
        elif action in ("edit_selected", "delete_selected", "open_selected"):
            table = self.current_table()
            if table is None or table.selected() is None:
                return False
            record_id = int(table.selected())
            if action == "edit_selected":
                if app.page == "units":
                    app.unit_dialog(record_id)
                elif app.page == "month" and app.tab == "payments":
                    app.payment_dialog(record_id)
                elif app.page == "month" and app.tab == "expenses":
                    app.expense_dialog(record_id)
                elif app.page == "month" and app.tab == "incomes":
                    app.income_dialog(record_id)
                else:
                    return False
            elif action == "delete_selected":
                if app.page == "units":
                    app.delete_unit()
                elif app.page == "month" and app.tab == "payments":
                    app.delete_record(table, app.db.delete_payment, "پرداخت انتخاب‌شده حذف شود؟")
                elif app.page == "month" and app.tab == "expenses":
                    app.delete_record(table, app.db.delete_expense, "هزینه انتخاب‌شده حذف شود؟")
                elif app.page == "month" and app.tab == "incomes":
                    app.delete_record(table, app.db.delete_income, "درآمد انتخاب‌شده حذف شود؟")
                else:
                    return False
            elif action == "open_selected":
                callback = getattr(table, "on_open", None)
                if not callable(callback):
                    return False
                callback()
        elif action in ("previous_month", "next_month"):
            if app.page != "month":
                return False
            app.month += -1 if action == "previous_month" else 1
            if app.month < 1:
                app.month, app.year = 12, app.year - 1
            elif app.month > 12:
                app.month, app.year = 1, app.year + 1
            app.render()
        else:
            return False
        return True

    @staticmethod
    def is_safe_shortcut(shortcut):
        normalized = normalize_shortcut(shortcut)
        if not normalized:
            return False
        parts = normalized.split("+")
        key = parts[-1]
        modifiers = set(parts[:-1])
        special_keys = {
            "Esc", "Enter", "Delete", "Backspace", "Insert", "Home", "End",
            "Left", "Right", "Up", "Down", "PageUp", "PageDown", "Tab",
            "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10",
            "F11", "F12", "F13", "F14", "F15", "F16", "F17", "F18",
            "F19", "F20", "F21", "F22", "F23", "F24",
        }
        return bool(modifiers.intersection({"Ctrl", "Alt"}) or key in special_keys)

    def set_binding(self, action, shortcut):
        if action not in DEFAULT_SHORTCUTS:
            raise KeyError(action)
        normalized = normalize_shortcut(shortcut)
        if normalized and not self.is_safe_shortcut(normalized):
            raise ValueError("unsafe_shortcut")
        self.bindings[action] = normalized

    def conflict_for(self, shortcut, except_action=None):
        normalized = normalize_shortcut(shortcut)
        if not normalized:
            return None
        return next((action for action, current in self.bindings.items()
                     if action != except_action and current and normalize_shortcut(current) == normalized), None)

    def reset_defaults(self):
        self.bindings = dict(DEFAULT_SHORTCUTS)

    def serialized(self):
        return json.dumps(self.bindings, ensure_ascii=False, sort_keys=True)


__all__ = ["SHORTCUT_DEFINITIONS", "DEFAULT_SHORTCUTS", "normalize_shortcut",
           "event_to_shortcut", "ShortcutManager"]
