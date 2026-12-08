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


if __name__ == "__main__":
    unittest.main()
