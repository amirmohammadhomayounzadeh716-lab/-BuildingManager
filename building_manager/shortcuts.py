"""Keyboard shortcut helpers shared by the Tkinter application."""
def clipboard_action_for_event(event):
    """Map physical key codes as well as keysyms so shortcuts work in any layout."""
    try:
        state = int(getattr(event, "state", 0) or 0)
    except (TypeError, ValueError):
        state = 0
    control = bool(state & 0x4)
    shift = bool(state & 0x1)
    keysym = str(getattr(event, "keysym", "") or "").lower()
    try:
        keycode = int(getattr(event, "keycode", 0) or 0)
    except (TypeError, ValueError):
        keycode = 0

    if control:
        if keycode == 67 or keysym == "c":
            return "copy"
        if keycode == 88 or keysym == "x":
            return "cut"
        if keycode == 86 or keysym == "v":
            return "paste"
        if keycode == 65 or keysym == "a":
            return "select_all"
        if shift and (keycode == 45 or keysym == "insert"):
            return "copy"
    if shift and (keycode == 45 or keysym == "insert"):
        return "paste"
    if shift and (keycode == 46 or keysym == "delete"):
        return "cut"
    return None
