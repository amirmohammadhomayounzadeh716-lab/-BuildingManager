import json
import unittest
from types import SimpleNamespace

from building_manager.shortcuts import (
    DEFAULT_SHORTCUTS, event_to_shortcut, load_shortcuts,
    normalize_shortcut, to_tk_sequence, validate_shortcuts,
)


class ShortcutConfigTests(unittest.TestCase):
    def test_defaults_are_unique(self):
        self.assertIsNone(validate_shortcuts(DEFAULT_SHORTCUTS))

    def test_normalize_modifier_order_and_aliases(self):
        self.assertEqual(normalize_shortcut("shift+control+p"), "Ctrl+Shift+P")
        self.assertEqual(normalize_shortcut("Ctrl+Esc"), "Ctrl+Escape")
        self.assertEqual(normalize_shortcut("return"), "Enter")
        self.assertEqual(normalize_shortcut("Ctrl+Alt+BackSpace"), "Ctrl+Alt+Backspace")

    def test_tk_sequence_conversion(self):
        self.assertEqual(to_tk_sequence("Ctrl+Shift+P"), "<Control-Shift-p>")
        self.assertEqual(to_tk_sequence("F2"), "<F2>")
        self.assertEqual(to_tk_sequence("Escape"), "<Escape>")
        self.assertEqual(to_tk_sequence("Ctrl+Alt+Backspace"), "<Control-Alt-BackSpace>")

    def test_event_conversion(self):
        self.assertEqual(event_to_shortcut(SimpleNamespace(keysym="p", state=0x0005)), "Ctrl+Shift+P")

    def test_duplicate_detection(self):
        shortcuts = dict(DEFAULT_SHORTCUTS)
        shortcuts["add_income"] = shortcuts["add_expense"]
        self.assertEqual(validate_shortcuts(shortcuts)[0], shortcuts["add_expense"])

    def test_disabled_and_reloaded_values(self):
        loaded = load_shortcuts(json.dumps({"copy": "", "refresh": "Ctrl+R"}))
        self.assertEqual(loaded["copy"], "")
        self.assertEqual(loaded["refresh"], "Ctrl+R")
        self.assertEqual(loaded["paste"], DEFAULT_SHORTCUTS["paste"])

    def test_invalid_stored_shortcut_falls_back_to_default(self):
        loaded = load_shortcuts(json.dumps({"copy": "Ctrl+C+X"}))
        self.assertEqual(loaded["copy"], DEFAULT_SHORTCUTS["copy"])


if __name__ == "__main__":
    unittest.main()
