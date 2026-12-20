import unittest
from pathlib import Path


class SettingsLayoutRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source_path = (
            Path(__file__).resolve().parents[1]
            / "building_manager"
            / "app.py"
        )
        cls.source = source_path.read_text(encoding="utf-8")

    def test_settings_has_five_non_ai_tabs(self):
        self.assertIn("tabs = [ttk.Frame(notebook) for _ in range(5)]", self.source)
        self.assertIn('"کلیدهای میانبر"]', self.source)
        self.assertNotIn("هوش مصنوعی", self.source)
        self.assertNotIn("AIChatWindow", self.source)

    def test_shortcut_tab_uses_the_last_settings_tab(self):
        self.assertIn("shortcut_outer = ttk.Frame(tabs[4])", self.source)
        self.assertNotIn("tabs[5]", self.source)

    def test_in_app_help_is_replaced_with_online_guide(self):
        self.assertNotIn("def page_help(", self.source)
        self.assertIn("def open_online_guide(self):", self.source)
        self.assertIn("guide.html", self.source)
        self.assertIn("command=self.open_online_guide", self.source)
        self.assertNotIn('self.show("help")', self.source)

    def test_ai_settings_and_api_fields_are_removed(self):
        for obsolete in (
            "ai_enabled_var",
            "ai_provider_var",
            "ai_voice_enabled_var",
            "ai_memory_text",
            "request_ai",
            "save_api_key",
        ):
            self.assertNotIn(obsolete, self.source)


if __name__ == "__main__":
    unittest.main()
