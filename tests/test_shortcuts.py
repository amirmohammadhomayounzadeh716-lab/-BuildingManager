import unittest

from building_manager.shortcuts import DEFAULT_SHORTCUTS, SHORTCUT_DEFINITIONS, normalize_shortcut


class ShortcutDefinitionTests(unittest.TestCase):
    def test_default_shortcuts_are_unique(self):
        values = [normalize_shortcut(value) for value in DEFAULT_SHORTCUTS.values() if value]
        self.assertEqual(len(values), len(set(values)))

    def test_each_action_has_one_default(self):
        self.assertEqual(len(DEFAULT_SHORTCUTS), len(SHORTCUT_DEFINITIONS))
        self.assertTrue(all(action in DEFAULT_SHORTCUTS for action, *_ in SHORTCUT_DEFINITIONS))

    def test_normalization_is_case_insensitive_for_modifiers(self):
        self.assertEqual(normalize_shortcut("control+shift+s"), "Ctrl+Shift+S")
        self.assertEqual(normalize_shortcut("alt+left"), "Alt+Left")

    def test_empty_shortcut_can_disable_an_action(self):
        self.assertIsNone(normalize_shortcut(""))
        self.assertIsNone(normalize_shortcut(None))

    def test_plain_printable_key_is_not_a_safe_global_shortcut(self):
        from building_manager.shortcuts import ShortcutManager
        self.assertFalse(ShortcutManager.is_safe_shortcut("A"))
        self.assertFalse(ShortcutManager.is_safe_shortcut("Shift+N"))
        self.assertTrue(ShortcutManager.is_safe_shortcut("Ctrl+Shift+N"))
        self.assertTrue(ShortcutManager.is_safe_shortcut("F6"))

    def test_windows_physical_key_mapping_supports_persian_layout(self):
        import os
        from types import SimpleNamespace
        from building_manager.shortcuts import event_to_shortcut
        if os.name == "nt":
            event = SimpleNamespace(keysym="Arabic_sheen", keycode=83, state=0x4)
            self.assertEqual(event_to_shortcut(event), "Ctrl+S")


if __name__ == "__main__":
    unittest.main()
