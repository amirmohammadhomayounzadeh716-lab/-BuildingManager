import unittest
from types import SimpleNamespace

from building_manager.shortcuts import clipboard_action_for_event


class ClipboardShortcutTests(unittest.TestCase):
    def event(self, keycode, keysym="", state=0):
        return SimpleNamespace(keycode=keycode, keysym=keysym, state=state)

    def test_control_shortcuts_use_physical_key_codes(self):
        self.assertEqual(clipboard_action_for_event(self.event(67, "چ", 0x4)), "copy")
        self.assertEqual(clipboard_action_for_event(self.event(88, "ط", 0x4)), "cut")
        self.assertEqual(clipboard_action_for_event(self.event(86, "ر", 0x4)), "paste")
        self.assertEqual(clipboard_action_for_event(self.event(65, "ش", 0x4)), "select_all")

    def test_alternate_clipboard_shortcuts(self):
        self.assertEqual(clipboard_action_for_event(self.event(45, "Insert", 0x4)), "copy")
        self.assertEqual(clipboard_action_for_event(self.event(45, "Insert", 0x1)), "paste")
        self.assertEqual(clipboard_action_for_event(self.event(46, "Delete", 0x1)), "cut")

    def test_unrelated_keys_are_ignored(self):
        self.assertIsNone(clipboard_action_for_event(self.event(66, "b", 0x4)))
        self.assertIsNone(clipboard_action_for_event(self.event(67, "c", 0)))


if __name__ == "__main__":
    unittest.main()
